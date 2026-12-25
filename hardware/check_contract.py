#!/usr/bin/env python3
"""Deterministic gate: contract vs Board A release bundle. No live EasyEDA check."""
import argparse, csv, hashlib, json, os, re, sys
p=argparse.ArgumentParser(); p.add_argument('--contract',required=True)
p.add_argument('--board-a',required=True); a=p.parse_args()
c=json.load(open(a.contract))['board_a']; errs=[]
def chk(cond,msg):
    print(('PASS ' if cond else 'FAIL ')+msg)
    if not cond: errs.append(msg)
# outline from Gerber GKO
gko=[f for f in os.listdir(os.path.join(a.board_a,'gerber')) if f.endswith('.GKO')][0]
t=open(os.path.join(a.board_a,'gerber',gko)).read()
pts=[(int(x)/1e5,int(y)/1e5) for x,y in re.findall(r'G01X(-?\d+)Y(-?\d+)D0[12]',t)]
w=max(x for x,y in pts)-min(x for x,y in pts); h=max(y for x,y in pts)-min(y for x,y in pts)
chk(abs(w-c['outline_mm'][0])<0.01 and abs(h-c['outline_mm'][1])<0.01,
    f"outline measured {w:.3f} x {h:.3f} mm vs contract {c['outline_mm']}")
# CPL/PnP
rows=list(csv.DictReader(open(os.path.join(a.board_a,'pnp.csv'))))
chk(len(rows)==c['cpl_rows'],f"CPL rows {len(rows)} == {c['cpl_rows']}")
chk(all(r['Layer']=='T' for r in rows),"CPL all top side")
oob=[r['Designator'] for r in rows if not(0<=float(r['Mid X'][:-2])<=w and 0<=float(r['Mid Y'][:-2])<=h)]
chk(not oob,f"CPL centroids inside outline (OOB: {oob})")
# BOM
bom=list(csv.DictReader(open(os.path.join(a.board_a,'bom.csv'))))
chk(len(bom)==c['bom_rows'],f"BOM rows {len(bom)} == {c['bom_rows']}")
chk(sum(int(r['quantity']) for r in bom)==c['bom_qty'],f"BOM qty == {c['bom_qty']}")
byref={}
for r in bom:
    for ref in r['reference'].split(','): byref[ref.strip()]=r['lcsc']
for ref,lcsc in c['locked_parts'].items():
    chk(byref.get(ref)==lcsc,f"locked {ref} = {lcsc} (found {byref.get(ref)})")
# manifest hashes
man=json.load(open(os.path.join(a.board_a,'manifest.json')))
bad=[]
for rel,sha in man['sha256'].items():
    fp=os.path.join(a.board_a,rel)
    if not os.path.exists(fp) or hashlib.sha256(open(fp,'rb').read()).hexdigest()!=sha: bad.append(rel)
chk(not bad,f"manifest SHA-256 {len(man['sha256'])} files (bad: {bad})")
print('RESULT:', 'FAIL '+str(errs) if errs else 'PASS')
sys.exit(1 if errs else 0)
