#!/usr/bin/env python3
"""Structural/render audit for generated visual assets.

This is intentionally conservative: it reports structural passes and keeps
human/browser inspection as a separate required status rather than pretending
that XML parsing proves visual quality.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
import json, re, sys, subprocess
ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'docs/assets'
errors=[]; warnings=[]; rows=[]
for p in sorted(ASSETS.rglob('*.svg')):
    raw=p.read_text(encoding='utf-8',errors='replace')
    row={'path':p.relative_to(ROOT).as_posix(),'xml_valid':False,'png':p.with_suffix('.png').exists(),'animations':len(re.findall(r'<animate(?:\s|>)',raw))+len(re.findall(r'<animateMotion(?:\s|>)',raw)),'human_review':'PENDING'}
    try:
        root=ET.fromstring(raw); row['xml_valid']=True
        vb=root.attrib.get('viewBox','')
        nums=vb.split()
        if len(nums)==4: row['viewBox']=vb
        else: errors.append(f'{p}: missing/invalid viewBox')
    except Exception as e: errors.append(f'{p}: invalid XML: {e}')
    if not row['png']: errors.append(f'{p}: missing PNG twin')
    fonts=[float(x) for x in re.findall(r'font-size=["\']([0-9.]+)',raw)]
    row['min_font']=min(fonts) if fonts else None
    if fonts and min(fonts)<15: warnings.append(f'{p.relative_to(ROOT).as_posix()}: font below 15px ({min(fonts)})')
    rows.append(row)
interactive=ROOT/'docs/assets/interactive/money-engine'
for fn in ('index.html','app.js','styles.css'):
    if not (interactive/fn).exists(): errors.append(f'interactive missing {fn}')
htmlp=interactive/'index.html'
if htmlp.exists():
    h=htmlp.read_text(encoding='utf-8')
    for marker in ('graph-data','source-data','app.js','styles.css','viewport','glcanvas','labels'): 
        if marker not in h: errors.append(f'interactive missing marker {marker}')
browser_report=ROOT/'docs/qa/money-engine_browser_qa.json'
browser_status='PENDING'
if browser_report.exists():
    try: browser_status=json.loads(browser_report.read_text(encoding='utf-8')).get('status','PENDING')
    except Exception: pass
report={'schema':'asrp.visual_audit.v1','structural_status':'PASS' if not errors else 'FAIL','human_browser_review':browser_status,'svg_count':len(rows),'errors':errors,'warnings':warnings,'files':rows}
(ROOT/'docs/qa/money_engine_visual_report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# Money engine visual audit','',f"Structural status: **{report['structural_status']}**",f"Human/browser inspection: **{browser_status}**",'',f"SVG files checked: {len(rows)}",f"Errors: {len(errors)}",f"Warnings: {len(warnings)}",'']
for x in errors: lines.append('- ERROR: '+x)
for x in warnings: lines.append('- WARNING: '+x)
lines += ['', 'This report does not claim that an SVG is aesthetically acceptable. Raster/browser inspection is a separate gate.']
(ROOT/'docs/qa/money_engine_visual_report.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(f"svg={len(rows)} errors={len(errors)} warnings={len(warnings)} human_review={browser_status}")
if errors: sys.exit(1)
