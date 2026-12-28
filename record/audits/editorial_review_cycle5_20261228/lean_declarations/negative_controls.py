"""Verify source/log receipt and reject three forged metadata variants."""
import argparse, copy, json, subprocess, sys, tempfile
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--root',default=str(Path(__file__).resolve().parents[4]));args=p.parse_args()
HERE=Path(__file__).parent
artifact=HERE/'declaration_receipt.json'
data=json.loads(artifact.read_text())
cmd=[sys.executable,str(HERE/'build_receipt.py'),'--root',args.root,'--check']
out=subprocess.run(cmd+['--artifact',str(artifact)],capture_output=True,text=True)
if out.returncode: raise RuntimeError(out.stderr)
print(out.stdout.strip())
for label,mutate in [
 ('forged_declaration',lambda d:d['cycle3'][0]['declarations'][0].update(declaration='Bgs.Mathlib.forged')),
 ('forged_hash',lambda d:d['cycle3'][0]['declarations'][0].update(source_sha256='0'*64)),
 ('forged_disclosure',lambda d:d['additional'][1]['declarations'][0].update(axiom_disclosure_lines=[{'axioms_raw':[]}]))]:
 changed=copy.deepcopy(data);mutate(changed)
 with tempfile.TemporaryDirectory() as t:
  f=Path(t)/'receipt.json';f.write_text(json.dumps(changed,ensure_ascii=False,indent=2)+'\n')
  out=subprocess.run(cmd+['--artifact',str(f)],capture_output=True,text=True)
  if out.returncode==0 or 'receipt contents changed' not in out.stderr:
   raise RuntimeError(label+': unexpected result '+out.stdout+out.stderr)
  print('PASS rejected',label)
