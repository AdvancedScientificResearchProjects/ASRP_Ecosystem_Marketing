#!/usr/bin/env python3
"""Gate 2 financial separation audit.

Ensures realized/owner-stated/modelled/target amounts are not merged into one
realized total and that unknown commissions remain unknown.
"""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
p=ROOT/'docs/valuation/data/money_engine_financial_edges.json'
d=json.loads(p.read_text(encoding='utf-8'))
errors=[]; stated=[]; modelled=[]; targets=[]; unknown=[]; received=[]
for e in d['edges']:
    status=e.get('status')
    if status=='OWNER_STATED_NOT_VERIFIED': stated.append(e['id'])
    elif status=='MODELLED_POTENTIAL': modelled.append(e['id'])
    elif status=='TARGET': targets.append(e['id'])
    elif status=='UNKNOWN': unknown.append(e['id'])
    if e.get('received') is True: received.append(e['id'])
    if e.get('commission_rate') is not None and not e.get('evidence'):
        errors.append(f"{e['id']} commission has no evidence")
    if 'commission' in e.get('line','').lower() and e.get('gross_amount') is not None and e.get('status')=='UNKNOWN':
        errors.append(f"{e['id']} unknown commission has amount")
    if status in {'TARGET','MODELLED_POTENTIAL','OWNER_STATED_NOT_VERIFIED'} and e.get('received') is True:
        errors.append(f"{e['id']} non-realized status marked received")
print(f"financial_edges={len(d['edges'])} received={len(received)} owner_stated={len(stated)} modelled={len(modelled)} target={len(targets)} unknown={len(unknown)}")
print(f"errors={len(errors)}")
for x in errors: print('ERROR:',x)
if errors: sys.exit(1)
