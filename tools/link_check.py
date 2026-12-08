#!/usr/bin/env python3
"""Polite external-link checker for the market registers and pages.

Usage: python3 tools/link_check.py [--limit N] [--recheck STATUS ...]
                                   [--report-only]
Writes docs/qa/link_check.json (cache, resumable) and docs/qa/link_check.md.
Standard library only; generic User-Agent; HEAD first, small GET fallback;
max 4 workers, 1 request at a time per host, >= 1 s between same-host
requests. Never tries to get round refusals.
"""
import csv, json, re, sys, threading, time, socket, ssl
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
OUT_JSON = ROOT / 'docs/qa/link_check.json'
OUT_MD = ROOT / 'docs/qa/link_check.md'
UA = 'link-check/1.0 (automated link checker)'
TIMEOUT, TRIES, PAUSE, HOST_GAP, WORKERS = 15, 2, 3.0, 1.0, 4
URL_RE = re.compile(r'https?://[^\s<>\]"\'`|]+')
CLASSES = ['ok', 'redirected', 'refused', 'gone', 'server_error',
           'dns_or_connect_failure', 'timeout', 'other']


def clean(u):
    u = u.rstrip('.,;:!?*_\\')
    while u.endswith(')') and u.count(')') > u.count('('):
        u = u[:-1]
    return u.rstrip('.,;:')


def collect():
    uses = {}
    def add(u, place):
        u = clean(u)
        if urlsplit(u).hostname:
            uses.setdefault(u, [])
            if place not in uses[u]:
                uses[u].append(place)
    for f in sorted((ROOT / 'docs/market/data').glob('*.csv')):
        with f.open(encoding='utf-8', newline='') as fh:
            rd = csv.reader(fh)
            head = next(rd)
            for row in rd:
                for i, cell in enumerate(row):
                    if i < len(head) and 'http' in cell:
                        for m in URL_RE.findall(cell):
                            add(m, f'{f.name}:{row[0]}:{head[i]}')
    pages = [ROOT / 'README.md', ROOT / 'README.ru.md']
    pages += sorted((ROOT / 'docs').rglob('*.md'))
    for p in pages:
        if not p.exists() or p.resolve() == OUT_MD.resolve():
            continue
        rel = p.relative_to(ROOT).as_posix()
        for n, line in enumerate(p.read_text(encoding='utf-8').splitlines(), 1):
            for m in URL_RE.findall(line):
                add(m, f'{rel}:{n}')
    return uses


_locks, _last, _glock = {}, {}, threading.Lock()


def throttle(host):
    with _glock:
        lk = _locks.setdefault(host, threading.Lock())
    return lk


def _ctx():
    for f in ('/etc/ssl/cert.pem', '/private/etc/ssl/cert.pem'):
        if Path(f).exists():
            return ssl.create_default_context(cafile=f)
    return ssl.create_default_context()


CTX = _ctx()


def request(url, method):
    req = urllib.request.Request(url, method=method, headers={
        'User-Agent': UA, 'Accept': '*/*'})
    opener = urllib.request.build_opener(urllib.request.HTTPSHandler(context=CTX))  # no cookies
    with opener.open(req, timeout=TIMEOUT) as r:
        if method == 'GET':
            r.read(4096)
        return r.status, r.geturl()


def one_attempt(url):
    host = urlsplit(url).hostname
    for method in ('HEAD', 'GET'):
        with throttle(host):
            wait = HOST_GAP - (time.time() - _last.get(host, 0))
            if wait > 0:
                time.sleep(wait)
            try:
                return request(url, method) + (None,)
            except urllib.error.HTTPError as e:
                code, err = e.code, None
                if method == 'HEAD' and code in (405, 501):
                    continue
                return code, url, None
            finally:
                _last[host] = time.time()
    return None


def classify_exc(e):
    s = str(e).lower()
    r = getattr(e, 'reason', e)
    if isinstance(e, (socket.timeout, TimeoutError)) or isinstance(r, (socket.timeout, TimeoutError)) or 'timed out' in s:
        return 'timeout', 'timed out'
    if isinstance(r, socket.gaierror):
        return 'dns_or_connect_failure', 'dns: ' + str(r)[:80]
    if isinstance(e, ConnectionResetError) or isinstance(r, ConnectionResetError) or 'reset by peer' in s:
        return 'refused', 'connection reset'
    if isinstance(r, ssl.SSLError) or 'ssl' in s or 'certificate' in s:
        return 'dns_or_connect_failure', 'tls: ' + str(r)[:80]
    if isinstance(r, OSError) or isinstance(e, OSError):
        return 'dns_or_connect_failure', str(r)[:80]
    return 'other', str(e)[:80]


def norm(u):
    p = urlsplit(u)
    h = (p.hostname or '').lower()
    h = h[4:] if h.startswith('www.') else h
    return h, (p.path or '/').rstrip('/') or '/'


def check(url):
    note = ''
    for attempt in range(TRIES):
        try:
            code, final, _ = one_attempt(url)
            status = None
        except Exception as e:  # noqa
            status, note = classify_exc(e)
            code, final = None, url
            if status in ('timeout', 'dns_or_connect_failure') and attempt + 1 < TRIES:
                time.sleep(PAUSE); continue
            break
        if code in (401, 403, 429, 999):
            status, note = 'refused', 'refused automated client'
        elif code in (404, 410):
            status = 'gone'
        elif code >= 500:
            status = 'server_error'
            if attempt + 1 < TRIES:
                time.sleep(PAUSE); continue
        elif 200 <= code < 300:
            status = 'ok'
            if norm(final) != norm(url):
                status = 'redirected'
                if norm(final)[1] == '/' and norm(url)[1] != '/':
                    note = 'lands on root path (possible soft-404)'
        else:
            status, note = 'other', f'http {code}'
        break
    rec = {'status': status, 'http': code, 'checked': date.today().isoformat()}
    if final != url:
        rec['final_url'] = final
    if note:
        rec['note'] = note
    return rec


def md_link(u):
    return f'<{u}>'


def report(data, total_found):
    L = ['# External link check', '',
         f'Run date: {date.today().isoformat()}', '',
         '**What this can and cannot tell.**', '',
         '- `ok` means the address answers. It does not',
         '  mean the cited number is still on the page.',
         '- `refused` and `timeout` are not dead links:',
         '  the site blocks robots or is slow. A human',
         '  with a browser must look.',
         '- `gone` (404/410) is the strongest signal;',
         '  a redirect to a home page may hide one.',
         '- Polite run: honest generic client name,',
         '  no cookies, no workarounds for blocks.', '']
    urls = sorted(data['urls'])
    by = {c: [u for u in urls if data['urls'][u].get('status') == c] for c in CLASSES}
    unchecked = [u for u in urls if 'status' not in data['urls'][u]]
    L += ['## Totals', '']
    for c in CLASSES:
        L.append(f'- {c}: {len(by[c])}')
    L.append(f'- not checked yet: {len(unchecked)}')
    L.append(f'- unique URLs: {len(urls)}')
    L.append('')

    def places(u):
        pl = data['urls'][u]['places']
        out = [f'  - `{x}`' for x in pl[:8]]
        if len(pl) > 8:
            out.append(f'  - and {len(pl) - 8} more')
        return out

    for c, title in (('gone', 'Gone (404/410)'),
                     ('dns_or_connect_failure', 'DNS or connection failure'),
                     ('server_error', 'Server error (5xx)')):
        L += [f'## {title}: {len(by[c])}', '']
        if not by[c]:
            L += ['None.', '']
        for u in by[c]:
            r = data['urls'][u]
            extra = f" ({r.get('note')})" if r.get('note') else ''
            L.append(f'- {md_link(u)}{extra}')
            L += places(u)
        L.append('')
    red = [u for u in by['redirected']
           if norm(u)[0] != norm(data['urls'][u]['final_url'])[0]
           or data['urls'][u].get('note')]
    L += [f'## Redirected to another host or to a root path: {len(red)}', '',
          f'(All redirected: {len(by["redirected"])}; the rest changed only the path.)', '']
    for u in red:
        r = data['urls'][u]
        L.append(f'- {md_link(u)}')
        L.append(f'  - now: {md_link(r["final_url"])}')
        if r.get('note'):
            L.append(f'  - note: {r["note"]}')
        L += places(u)[:3]
    L.append('')
    hosts = {}
    for u in by['refused']:
        hosts[urlsplit(u).hostname] = hosts.get(urlsplit(u).hostname, 0) + 1
    L += [f'## Refused automated client: {len(by["refused"])}', '',
          'Need a human with a browser. Count per host:', '']
    for h, n in sorted(hosts.items(), key=lambda x: (-x[1], x[0])):
        L.append(f'- {h}: {n}')
    L.append('')
    th = {}
    for u in by['timeout'] + by['other']:
        th[urlsplit(u).hostname] = th.get(urlsplit(u).hostname, 0) + 1
    L += [f'## Timeout or other: {len(by["timeout"]) + len(by["other"])}', '',
          'Not evidence of a dead link. Count per host:', '']
    for h, n in sorted(th.items(), key=lambda x: (-x[1], x[0])):
        L.append(f'- {h}: {n}')
    L.append('')
    OUT_MD.write_text('\n'.join(L), encoding='utf-8')


def main():
    args = sys.argv[1:]
    limit = int(args[args.index('--limit') + 1]) if '--limit' in args else None
    recheck = set()
    for i, a in enumerate(args):
        if a == '--recheck':
            recheck.add(args[i + 1])
    cache = {}
    if OUT_JSON.exists():
        cache = json.loads(OUT_JSON.read_text(encoding='utf-8')).get('urls', {})
    uses = collect()
    data = {'urls': {}}
    for u, pl in uses.items():
        rec = dict(cache.get(u, {}))
        rec['places'] = pl
        data['urls'][u] = rec
    todo = [u for u in sorted(uses)
            if 'status' not in data['urls'][u] or data['urls'][u]['status'] in recheck]
    if '--report-only' in args:
        todo = []
    if limit:
        todo = todo[:limit]
    print(f'unique {len(uses)}, to check {len(todo)}', flush=True)

    def save():
        data['run_date'] = date.today().isoformat()
        data['urls'] = {u: data['urls'][u] for u in sorted(data['urls'])}
        OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

    # interleave hosts so workers are not stuck on one host
    def worker(u):
        data['urls'][u].update(check(u))
        return u
    done = 0
    with ThreadPoolExecutor(WORKERS) as ex:
        for u in ex.map(worker, todo):
            done += 1
            if done % 25 == 0:
                save(); print(done, flush=True)
    save()
    report(data, len(uses))


if __name__ == '__main__':
    main()
