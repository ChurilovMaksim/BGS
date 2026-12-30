"""Independent exact candidate port diff parity (no repository editing)."""
import subprocess,hashlib,yaml
from pathlib import Path
D=Path(__file__).resolve().parents[2]/'dimension-global/ci-reconcile-692/candidate';P=Path(__file__).resolve().parents[2]/'dimension-global/ci-sharding-poc/repo'
old='6ab5b7b4c699cc7fcb945b76cf708ec8d2d87c77'; prev='803104134dc1aef3624ff2c1ef3eb2a2bfdf110f';base='080d942c834322ea67446297c01374b32a553055';new='267798f1597e7d7e01f0d7ead50cb49ff204704d'
assert subprocess.check_output(['git','-C',str(D),'rev-parse','HEAD'],text=True).strip()==new
assert subprocess.check_output(['git','-C',str(D),'rev-parse','HEAD^{tree}'],text=True).strip()=='616428250889579fb56e385527f7756e021fe78d'
assert not subprocess.check_output(['git','-C',str(D),'status','--porcelain'],text=True).strip()
files=['computations/maintenance/aggregate_workspace_shards.py','computations/maintenance/assemble_explicit_replays.py','computations/maintenance/explicit_replay_receipt.py','computations/maintenance/tests/test_workspace_sharding.py','computations/maintenance/workspace_sharding.py']
for f in files:
    x=subprocess.check_output(['git','-C',str(P),'show',prev+':'+f]);y=(D/f).read_bytes();assert x==y,f
    print('BYTE IDENTICAL',f,hashlib.sha256(y).hexdigest())
for f in ['.github/workflows/ci.yml','computations/maintenance/verify_workspace.py']:
    p=subprocess.check_output(['git','-C',str(P),'diff','--unified=0',old,prev,'--',f],text=True)
    q=subprocess.check_output(['git','-C',str(D),'diff','--unified=0',base,new,'--',f],text=True)
    def delta(s):return [l for l in s.splitlines() if l.startswith(('+','-')) and not l.startswith(('+++','---'))]
    assert delta(p)==delta(q),f
    print('EXACT INSERT/DELETE DELTA',f,len(delta(p)))
a=yaml.safe_load(subprocess.check_output(['git','-C',str(D),'show',base+':.github/workflows/ci.yml'],text=True));b=yaml.safe_load((D/'.github/workflows/ci.yml').read_text())
xs=a['jobs']['computation']['steps'];ys=b['jobs']['computation-replays']['steps'];ix=next(i for i,s in enumerate(xs)if s.get('name')=='Replay half-clock geometric collision counts');jx=next(i for i,s in enumerate(ys)if s.get('name')=='Replay half-clock geometric collision counts')
assert xs[ix:-1]==ys[jx:-2] and len(xs[ix:-1])==131
assert xs[ix-1]['run'].splitlines()[-1]==ys[jx-1]['run'].splitlines()[-1]
assert b['jobs']['computation']['needs']==['scientific-registry','repository-structure','computation-preflight','computation-workspace','computation-replays']
assert b['jobs']['computation']['if']=='always()';assert b['jobs']['computation-workspace']['strategy']['matrix']['shard']==list(range(8));assert b['jobs']['computation-workspace']['strategy']['fail-fast'] is False
print('131 EXACT replay groups + supplement + needs/always + 8 shards/fail-fast: PASS')
changes=subprocess.check_output(['git','-C',str(D),'diff','--name-only',base,new],text=True).splitlines()
assert set(changes)==set(files)|{'.github/workflows/ci.yml','computations/maintenance/verify_workspace.py'}
print('Only exactly seven approved CI files changed.')
