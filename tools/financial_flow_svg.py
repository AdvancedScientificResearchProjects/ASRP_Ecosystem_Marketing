#!/usr/bin/env python3
"""Create a readable, evidence-separated static financial-flow scheme."""
from pathlib import Path
import html, json

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'docs/valuation/data'
OUT = ROOT / 'docs/assets/infographics'
OUT.mkdir(parents=True, exist_ok=True)

COLORS = {'VERIFIED_REPOSITORY_EVIDENCE':'#34d399','MODELLED_POTENTIAL':'#818cf8','OWNER_STATED_NOT_VERIFIED':'#94a3b8','TARGET':'#38bdf8','UNKNOWN':'#94a3b8','REQUIRES_VERIFICATION':'#94a3b8'}
RU_LINES = {'DAAT Crystal stated sales':'Заявленные продажи кристалла DAAT','Chocolate stated sales':'Заявленные продажи шоколада','Course fees':'Оплата курсов','Neurointerface dealer commission':'Дилерская комиссия нейроинтерфейсов','Sleep partner affiliate commission':'Affiliate-комиссия товаров сна','Media CPM/CPC/video/sponsorship':'CPM/CPC/видео/спонсорство медиа','ASRP.science APC/subscription':'APC/подписка ASRP.science','Funding participation expected value':'Ожидаемая стоимость участия в финансировании','UAP/defence programme target':'Цель программы UAP/обороны','ASRP.shop year-one scenarios':'Сценарии ASRP.shop на первый год'}
RU_BASIS = {'10 × $3,500':'10 × $3 500','60 × €50; conversion used in existing valuation':'60 × €50; конверсия из текущей оценки','price and paid enrolment count not located':'цена и число оплативших не найдены','percentage and executed agreement unknown':'процент и подписанный договор неизвестны','affiliate terms not located':'affiliate-условия не найдены','model requires traffic, rate cards and platform eligibility':'модели нужны трафик, тарифы и допуск платформ','official price list and payment records not located':'официальный прайс-лист и платежи не найдены','probability-weighted model; 12 submissions, 0 awards calibration':'вероятностная модель; калибровка 12 заявок, 0 наград','target envelope per programme':'целевой диапазон программы','existing store model scenarios; not realized sales':'сценарии магазина; не реализованные продажи'}
RU_STATUS = {'OWNER_STATED_NOT_VERIFIED':'ЗАЯВЛЕНО · НЕ ПРОВЕРЕНО','MODELLED_POTENTIAL':'МОДЕЛЬНЫЙ ПОТЕНЦИАЛ','TARGET':'ЦЕЛЬ','UNKNOWN':'НЕИЗВЕСТНО','VERIFIED_REPOSITORY_EVIDENCE':'ПРОВЕРЕНО'}

def fmt(f):
    if f.get('gross_amount_low') is not None: return f"${f['gross_amount_low']:,.0f}–${f['gross_amount_high']:,.0f}"
    if f.get('gross_amount_base') is not None: return f"${f['gross_amount_low']:,.0f} / ${f['gross_amount_base']:,.0f} / ${f['gross_amount_high']:,.0f}"
    if f.get('gross_amount') is not None: return '$' + f"{f['gross_amount']:,.0f}"
    return 'UNKNOWN'

def esc(s): return html.escape(str(s or ''))

def svg(lang):
    en = lang == 'en'
    graph = json.loads((DATA/'money_engine_v2.json').read_text())
    fin = json.loads((DATA/'money_engine_financial_edges.json').read_text())['edges']
    nodes = {n['id']: n for n in graph['nodes']}
    received = sum(f.get('gross_amount',0) or 0 for f in fin if f.get('received'))
    owner = sum(f.get('gross_amount',0) or 0 for f in fin if f['status']=='OWNER_STATED_NOT_VERIFIED')
    model = sum((f.get('gross_amount_base') if f.get('gross_amount_base') is not None else f.get('gross_amount',0)) or 0 for f in fin if f['status']=='MODELLED_POTENTIAL')
    target_low = sum(f.get('gross_amount_low',0) or 0 for f in fin if f['status']=='TARGET')
    target_high = sum(f.get('gross_amount_high',0) or 0 for f in fin if f['status']=='TARGET')
    W,H=2400,1540
    title = 'ASRP MONEY ENGINE — FINANCIAL FLOW' if en else 'ФИНАНСОВЫЙ ДВИГАТЕЛЬ ASRP — ДЕНЕЖНЫЕ ПОТОКИ'
    subtitle = 'Evidence → activity → monetisation line → status gate. Amounts are not additive.' if en else 'Доказательства → деятельность → линия монетизации → статус. Суммы не складываются автоматически.'
    out=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="title desc"><title id="title">{esc(title)}</title><desc id="desc">{esc(subtitle)}</desc><defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 0 L 10 5 L 0 10 z" fill="#38bdf8"/></marker><filter id="shadow"><feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#0b1220" flood-opacity=".6"/></filter><style>text{{font-family:&apos;DejaVu Sans&apos;, &apos;Liberation Sans&apos;, Arial, Helvetica, &apos;Segoe UI&apos;, sans-serif}}.card{{filter:url(#shadow)}}.small{{font-size:15px}}.label{{font-size:17px;font-weight:700}}.amount{{font-size:26px;font-weight:800}}.status{{font-size:15px;font-weight:800;letter-spacing:.04em}}.route{{stroke:#38bdf8;stroke-width:3;fill:none;marker-end:url(#arrow)}}.stage{{fill:#121e34;stroke:#2a3b5e;stroke-width:2}}.metric{{fill:#0f1a2e;stroke:#2a3b5e;stroke-width:2}}</style></defs><rect width="100%" height="100%" fill="#0b1220"/>''']
    out.append(f'<text x="60" y="65" fill="#e8eef8" font-size="35" font-weight="800">{esc(title)}</text><text x="60" y="99" fill="#a5b4ce" font-size="18">{esc(subtitle)}</text>')
    metrics=[('RECEIVED CASH' if en else 'ПОЛУЧЕНО ДЕНЕГ',f'${received:,.0f}','verified receipts only' if en else 'только receipts', '#34d399'),('OWNER-STATED' if en else 'ЗАЯВЛЕНО',f'${owner:,.0f}','not verified' if en else 'не проверено','#94a3b8'),('MODELLED BASE' if en else 'МОДЕЛЬНАЯ БАЗА',f'${model:,.0f}','potential, not cash' if en else 'потенциал, не деньги','#818cf8'),('TARGET' if en else 'ЦЕЛЬ',f'${target_low/1e6:.0f}–${target_high/1e6:.0f}M','not awarded' if en else 'не присуждено','#38bdf8')]
    for i,(lab,val,note,c) in enumerate(metrics):
        x=60+i*565;out.append(f'<rect class="metric card" x="{x}" y="130" width="535" height="105" rx="12"/><rect x="{x}" y="130" width="535" height="6" rx="3" fill="{c}"/><text x="{x+20}" y="165" fill="#a5b4ce" font-size="15" font-weight="700">{esc(lab)}</text><text x="{x+20}" y="202" fill="#e8eef8" font-size="30" font-weight="800">{esc(val)}</text><text x="{x+350}" y="198" fill="{c}" font-size="15" text-anchor="middle">{esc(note)}</text>')
    stages=[('1','EVIDENCE / ACTIVITY' if en else 'ДОКАЗАТЕЛЬСТВА / ДЕЯТЕЛЬНОСТЬ'),('2','MONETISATION LINE' if en else 'ЛИНИЯ МОНЕТИЗАЦИИ'),('3','STATUS GATE' if en else 'ГЕЙТ СТАТУСА'),('4','REINVEST / NEXT STEP' if en else 'РЕИНВЕСТ / СЛЕДУЮЩИЙ ШАГ')]
    sx=[60,640,1220,1800]
    for i,(num,lab) in enumerate(stages):
        x=sx[i];out.append(f'<rect class="stage card" x="{x}" y="270" width="500" height="82" rx="12"/><circle cx="{x+34}" cy="311" r="20" fill="#38bdf8"/><text x="{x+34}" y="318" fill="#0f1a2e" text-anchor="middle" font-size="18" font-weight="800">{num}</text><text x="{x+70}" y="317" fill="#e8eef8" font-size="17" font-weight="800">{esc(lab)}</text>')
        if i<3: out.append(f'<path class="route" d="M{x+505} 311 H {sx[i+1]-12}"/>')
    note = 'Each row is one separate financial line. Status controls whether it can be called cash.' if en else 'Каждая строка — отдельная финансовая линия. Статус определяет, можно ли считать её полученными деньгами.'
    out.append(f'<text x="60" y="395" fill="#38bdf8" font-size="18" font-weight="700">{esc(note)}</text>')
    for idx,f in enumerate(fin):
        col=idx//5; row=idx%5; x=60+col*1160; y=440+row*198; c=COLORS.get(f['status'],'#a5b4ce'); src=nodes.get(f['from'],{}); dst=nodes.get(f['to'],{})
        route=f"{src.get('label_en' if en else 'label_ru',f['from'])}  →  {dst.get('label_en' if en else 'label_ru',f['to'])}"
        status=f['status'].replace('_',' ') if en else RU_STATUS.get(f['status'],f['status'])
        basis=f.get('basis','') if en else RU_BASIS.get(f.get('basis',''),f.get('basis',''))
        line=f['line'] if en else RU_LINES.get(f['line'],f['line'])
        received=('Received: YES' if en else 'Получено: ДА') if f.get('received') else ('Received: NO / not evidenced' if en else 'Получено: НЕТ / не доказано')
        out.append(f'<g class="card"><rect x="{x}" y="{y}" width="1090" height="170" rx="12" fill="#0f1a2e" stroke="#2a3b5e" stroke-width="2"/><rect x="{x}" y="{y}" width="9" height="170" rx="4" fill="{c}"/><text x="{x+28}" y="{y+31}" fill="#e8eef8" class="label">{esc(line)}</text><text x="{x+28}" y="{y+61}" fill="#a5b4ce" class="small">{esc(route)}</text><text x="{x+28}" y="{y+112}" fill="{c}" class="amount">{esc(fmt(f) if en else fmt(f).replace('UNKNOWN','НЕИЗВЕСТНО'))}</text><text x="{x+340}" y="{y+108}" fill="#e8eef8" class="small">{esc(basis[:72])}</text><rect x="{x+825}" y="{y+22}" width="235" height="32" rx="16" fill="{c}" opacity=".18"/><text x="{x+942}" y="{y+44}" text-anchor="middle" fill="{c}" class="status">{esc(status)}</text><text x="{x+340}" y="{y+139}" fill="#a5b4ce" class="small">{esc(received)}</text></g>')
    foot='OWNER-STATED ≠ VERIFIED · MODELLED ≠ RECEIVED · TARGET ≠ AWARDED · UNKNOWN = DO NOT INVENT A RATE' if en else 'ЗАЯВЛЕНО ≠ ПРОВЕРЕНО · МОДЕЛЬ ≠ ПОЛУЧЕНО · ЦЕЛЬ ≠ ПРИСУЖДЕНО · НЕИЗВЕСТНО = НЕ ПРИДУМЫВАТЬ СТАВКУ'
    out.append(f'<text x="60" y="1510" fill="#e8eef8" font-size="17" font-weight="800">{esc(foot)}</text></svg>')
    return '\n'.join(out)

for lang in ('en','ru'):
    (OUT/f'money-engine-financial.{lang}.svg').write_text(svg(lang), encoding='utf-8')
print('financial SVGs written')
