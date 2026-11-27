#!/usr/bin/env python3
"""Combine response CSVs from Claude/Qwen arms and run the common CVS-2 scorer."""
import argparse, csv, subprocess, sys
from pathlib import Path
ap=argparse.ArgumentParser()
ap.add_argument('--prompts',required=True); ap.add_argument('--gold',required=True)
ap.add_argument('--responses',nargs='+',required=True,help='One or more raw response CSV files')
ap.add_argument('--out',required=True)
a=ap.parse_args(); out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
rows=[]; fields=[]; seen=set()
for name in a.responses:
    with open(name,encoding='utf-8',newline='') as f:
        reader=csv.DictReader(f)
        for k in reader.fieldnames or []:
            if k not in fields: fields.append(k)
        for row in reader:
            key=(row.get('model_label'),row.get('id'))
            if key in seen: raise SystemExit(f'Duplicate model/item response across files: {key}')
            seen.add(key); rows.append(row)
if not rows: raise SystemExit('No response rows supplied')
combined=out/'combined_responses_PRIVATE.csv'
with combined.open('w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
scorer=Path(__file__).with_name('score_study.py')
subprocess.run([sys.executable,str(scorer),'--prompts',a.prompts,'--gold',a.gold,'--responses',str(combined),'--out',str(out/'scored')],check=True)
print('Combined response rows:',len(rows),'| distinct models:',len({r.get('model_label') for r in rows}))
print('Scored outputs:',out/'scored')
