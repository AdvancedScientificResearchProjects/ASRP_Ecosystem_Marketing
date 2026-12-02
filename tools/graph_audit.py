#!/usr/bin/env python3
"""Gate 2 graph consistency audit for money_engine_v2.json."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'docs/valuation/data/money_engine_v2.json'
d=json.loads(p.read_text(encoding='utf-8'))
errors=[]; warnings=[]
node_ids={n['id'] for n in d['nodes']}; edge_ids={e['id'] for e in d['edges']}
for e in d['edges']:
    if e['from'] not in node_ids or e['to'] not in node_ids: errors.append(f"edge {e['id']} references missing node")
    if e['status'] not in {'VERIFIED_REPOSITORY_EVIDENCE','VERIFIED_PUBLIC_ASSET','PUBLIC_SOURCE','MODELLED_POTENTIAL','OWNER_STATED_NOT_VERIFIED','TARGET','CONCEPT','UNKNOWN','REQUIRES_VERIFICATION','PUBLIC_SOURCE_UNRETRIEVED'}: errors.append(f"edge {e['id']} invalid status")
    if not e.get('evidence'): warnings.append(f"edge {e['id']} has no evidence")
for c in d['contours']:
    missing=[x for x in c['edge_ids'] if x not in edge_ids]
    if missing: errors.append(f"contour {c['id']} missing edges {missing}")
    if not c.get('status'): errors.append(f"contour {c['id']} missing status")
for n in d['nodes']:
    if n['status']=='OWNER_STATED_NOT_VERIFIED' and 'NOT' not in (n.get('detail_en','')+' '+n.get('detail_ru','')).upper() and n['id'] in {'daat','chocolate'}:
        warnings.append(f"owner-stated node {n['id']} detail should state not verified")
print(f"nodes={len(d['nodes'])} edges={len(d['edges'])} contours={len(d['contours'])}")
print(f"errors={len(errors)} warnings={len(warnings)}")
for x in errors: print('ERROR:',x)
for x in warnings[:20]: print('WARNING:',x)
if errors: sys.exit(1)
