#!/usr/bin/env python3
"""Replay scoped independent exact guards for immutable separate drafts #556 and #558.
No registration or merge, new Lean compilation, or proof of original pin.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
import json,os,subprocess,sys,hashlib
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parents[2]
E=ROOT/'evidence/executions/20261227/legacy_batch100'
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def gitblob(p):
    b=p.read_bytes()
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
env=os.environ.copy();env.pop('PYTHONOPTIMIZE',None)
env.update(PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
seen=set()
for folder,head,tree in [
    ('parallel_frontier_e3ea9d2a_20261227','e3ea9d2a4a7d20bf5248028063f02b5b46848af3','a5e92834eabc3a356386c8fc530c784c2934e3d0'),
    ('parallel_frontier_74381ba3_20261227','74381ba36121129df0f249ac555951a9ff0726d2','8f4bf1d6f044466ab678170e628d40a0bd079b8c')
]:
    d=read(ROOT/'record/audits'/folder/'index.json')
    assert d['head']==head and d['tree']==tree
    for v in d['items']:
        ids=set(v['ids']);assert len(ids)==len(v['ids']) and not seen&ids;seen|=ids
        f=ROOT/v['script'];assert f.is_relative_to(E)
        r=subprocess.run([sys.executable,str(f)],cwd=f.parent,env=env,check=True,capture_output=True,text=True,timeout=300)
        print(min(ids),max(ids),len(ids),r.stdout.strip().splitlines()[-1])
        blobmap={line.split()[-1].split('/')[-1]:line.split()[2] for line in (ROOT/v['pinned_blobs']).read_text().splitlines()}
        for s in f.parent.glob('verify*.py'):
            assert gitblob(s)==blobmap[s.name],s
assert seen=={f'BGS-TRACE-{i}' for i in range(1800,1815)}
p=E/'trace173-progress';d=read(p/'snapshot.json')
assert d['expected_intervals']==93 and d['completed_intervals']==len(d['rows'])<93
for i,r in enumerate(d['rows']):
    assert i==r['interval_index'];f=p/f'hardened_{i:03}.json';assert sha(f)==r['sha256']
    c=read(f);assert c['idx']==i and len(c['subcases'])==4 and {a['a'] for a in c['subcases']}==set(range(4))
    assert all(a['valid'] is True and 0<=a['rho']<1 and a['C']>=0 for a in c['subcases'])
    rho=max(F(a['rho']) for a in c['subcases'])+F(1,10**7)
    cap=sum(F(a['C']) for a in c['subcases'])*F(1000001,1000000)
    assert rho<F('.999820') and cap<F('1.43e7')
print('TRACE173 partial direct receipt census',d['completed_intervals'],'of 93; all recorded strict padded caps.')
print('Separate TRACE208 memory stops are diagnostic only; no V-certified record asserted.')
