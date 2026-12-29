from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess as s, json, os, shutil
H=Path('/workspace/shared/hilbert/dec29/handoff/reconcile'); root=Path.cwd()
a=json.loads(Path('evidence/research/hilbert_2201_2208_20261229/structural-gates.json').read_text())
a += [dict(name='inventory',command=['python','-B','computations/maintenance/reconcile_claim_inventory.py','--check']),dict(name='references',command=['python','-B','computations/maintenance/audit_manuscript_references.py']),dict(name='stage11',command=['python','-B','computations/maintenance/tests/test_hilbert_stage11_sources.py'])]
a=[x for x in a if Path(x['command'][2]).is_file()]
env=os.environ.copy();env['PYTHONDONTWRITEBYTECODE']='1'
if shutil.which('pandoc') is None: env['PATH']='/tmp/hilbert-pandoc:'+env['PATH']
def run(x):
 n=x['name'];c=x['command'];p=s.run(c,env=env,stdout=s.PIPE,stderr=s.STDOUT);(H/(n+'.log')).write_bytes(p.stdout);print(n,p.returncode,p.stdout[-250:].decode(errors='replace'),flush=True);return (n,p.returncode)
with ThreadPoolExecutor(5) as pool:out=list(pool.map(run,a))
(H/'gate_status.json').write_text(json.dumps(out,indent=2)+'\n');assert all(rc==0 for n,rc in out)
