from pathlib import Path
import shutil,sys
if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
repo=Path(sys.argv[1]).resolve(); out=Path(sys.argv[2]).resolve(); assert out!=repo and repo not in out.parents
assert all(c not in str(out) for c in "'\\{}\n\r"); assert not out.exists() or not any(out.iterdir()),'Scratch must be empty'
for n in ['6','12','13']:
 for d in ['code','logs']:(out/('N'+n)/d).mkdir(parents=True,exist_ok=True)
for n,name in [('6','cert_core.py'),('12','a_ops.py'),('12','f_adapted.py'),('13','c_replay.py')]:
 src=repo/'computations/verification'/('lineN'+n)/'code'/name
 s=src.read_text().replace('/workspace/bgs-lineN',str(out)); assert '/workspace/bgs-lineN' not in s
 (out/('N'+n)/'code'/name).write_text(s)
shutil.copy2(repo/'computations/verification/lineN6/logs/n_cert.json',out/'N6/logs/n_cert.json')
