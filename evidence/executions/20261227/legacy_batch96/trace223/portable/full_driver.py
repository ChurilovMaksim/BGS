if not __debug__:
    raise SystemExit('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import os,sys,pathlib,json,subprocess,hashlib
from flint import arb,ctx
ctx.prec=128
base=pathlib.Path(os.environ['BGS_REPO'])/'computations/verification/lineJ/logs/cert'
files=sorted(p for p in base.glob('*.json') if p.name.endswith(('_rest.json','_dom.json','_disc.json')))
assert sum(p.name.endswith('_rest.json') for p in files)==122
assert sum(p.name.endswith('_dom.json') for p in files)==6
assert sum(p.name.endswith('_disc.json') for p in files)==6
C='1:3,2:1,0:1,1:2,1:5,0:3,1:0,0:2'
def run(argv,log):
    with open(log,'w') as f: subprocess.run([sys.executable]+argv,stdout=f,stderr=subprocess.STDOUT,check=True)
def digest(f):
    with open(f,'rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
audit=[]
for a in (2,-2):
 for s in (0,2,4,6):
  for typ in ('V','E'):
   prefix=f'{typ}_{a}_s{s}'
   params=['5','1.2','60','2.5','150','40',C,prefix,'128','60'] if typ=='V' else ['4','0.8','40','2.5','150','40',C,prefix,'128','40']
   os.environ['BGS_SECTOR']=str(s)
   run(['certG_build_sector.py',typ,str(9 if a==2 else 15),str(a)]+params,f'build_{prefix}.log')
   for p in files:
    if not p.name.startswith(prefix+'_b'):continue
    old=json.load(open(p)); argv=old['provenance']['argv']
    assert pathlib.Path(argv[0]).name in ('rig_spec.py','rig_dom3b.py','rig_disc.py')
    assert pathlib.Path(argv[1]).name==prefix and pathlib.Path(argv[-1]).name==p.name
    cmd=[pathlib.Path(argv[0]).name,prefix,*argv[2:-1],p.name]
    run(cmd,p.with_suffix('.log').name)
    res=json.load(open(p.name))
    if p.name.endswith('_rest.json'): assert res['certified'] and arb(res['F_R2_str'])<1
    elif p.name.endswith('_dom.json'): assert res['best']['certified'] and res['best']['count']==3 and arb(res['best']['F_str'])<1
    else: assert res['best']['certified'] and res['best']['count_in_disc']==1 and arb(res['best']['F_str'])<1
    b=int(argv[2]); md=digest(f'{prefix}_b{b}_mid.npy'); rd=digest(f'{prefix}_b{b}_rad.npy')
    audit.append(dict(file=p.name,mid_sha256=md,rad_sha256=rd,mid_matches_archive=md==old['provenance']['mid_sha256'],rad_matches_archive=rd==old['provenance']['rad_sha256']))
    json.dump(audit,open('full_fresh_records.json','w'),indent=2)
    print(p.name,'fresh PASS',flush=True)
   # Optional disk-bound strategy: only delete generated matrix files after all this prefix's certificates are verified and their hashes persisted.
   if os.environ.get('BGS_DROP_RAW')=='1':
    for b in range(8):
     for kind in ('mid','rad'):pathlib.Path(f'{prefix}_b{b}_{kind}.npy').unlink()
assert len(audit)==134
print('Fresh 134/134 source spectral certificates (not a fresh total-growth proof; reassemble independently).')
