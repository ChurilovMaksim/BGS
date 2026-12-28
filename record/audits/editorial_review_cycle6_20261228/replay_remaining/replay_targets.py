#!/usr/bin/env python3
"""Replay exactly selected previously reviewed finite guards, never full analytic proofs."""
if not __debug__:
    raise RuntimeError('Normal interpreter required')
import argparse,hashlib,json,os,pathlib,subprocess,sys,time
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--root',type=pathlib.Path,required=True)
p.add_argument('--targets',type=pathlib.Path,required=True)
p.add_argument('--output',type=pathlib.Path,required=True)
p.add_argument('--timeout',type=int,default=120)
p.add_argument('--optimized',action='store_true')
a=p.parse_args();root=a.root.resolve();targets=json.loads(a.targets.read_text());env=os.environ.copy();env.pop('PYTHONOPTIMIZE',None);env.update(PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',SYMPY_GROUND_TYPES='python');failed=False
sha=lambda b:hashlib.sha256(b).hexdigest()
for row in targets:
    path=(root/row['file']).resolve()
    assert path.is_relative_to(root) and path.suffix=='.py' and path.is_file() and sha(path.read_bytes())==row['sha256']
with a.output.open('w') as o:
    for row in targets:
        path=root/row['file'];start=time.monotonic();record={k:row[k] for k in ('file','sha256','claims','batches','asserts','debug_guards')};record['optimized']=a.optimized
        try:
            r=subprocess.run([sys.executable,*(['-O'] if a.optimized else []),str(path)],cwd=root,env=env,capture_output=True,timeout=a.timeout);record.update(return_code=r.returncode,stdout_sha256=sha(r.stdout),stderr_sha256=sha(r.stderr),stdout=r.stdout.decode(errors='replace'),stderr=r.stderr.decode(errors='replace'))
            # Assertion-based verifiers should explicitly fail on -O; direct explicit checks should remain functional.
            ok=(r.returncode!=0 if a.optimized and row['debug_guards'] else r.returncode==0)
            record['expected_exit_met']=ok;failed|=not ok
        except subprocess.TimeoutExpired as e:
            stdout=e.stdout or b'';stderr=e.stderr or b'';record.update(return_code=None,status='timeout',stdout_sha256=sha(stdout),stderr_sha256=sha(stderr),stdout=stdout.decode(errors='replace'),stderr=stderr.decode(errors='replace'),expected_exit_met=False);failed=True
        record['elapsed_seconds']=round(time.monotonic()-start,3)
        o.write(json.dumps(record)+'\n');o.flush();print(record['file'],record['return_code'],record['elapsed_seconds'],record['expected_exit_met'],flush=True)
raise SystemExit(int(failed))
