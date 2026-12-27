if not __debug__:raise RuntimeError('nonoptimized only')
from pathlib import Path
from fractions import Fraction as Q
from flint import arb,ctx
import json,hashlib
ctx.prec=160
D=Path('/tmp/legacy-spectrum-fast')
J=Path('/tmp/legacy-recheck223')
S=Path('/workspace/scratch/c12a6acdc42e/bgs-fast-spectrum')
src=Path('/tmp/bgs-audit-main/computations/verification/lineJ/logs/cert')
def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        while x:=f.read(1<<20):h.update(x)
    return h.hexdigest()
done=0
for archival in sorted(src.glob('*_dom.json')):
    name, b=archival.stem.rsplit('_b',1); b=int(b.split('_')[0])
    pre=(J/name) if name=='V_2_s4' else S/name
    for typ in ('dom','disc'):
        p=(J/(typ+'.json')) if name=='V_2_s4' and b==1 else D/f'actual_trace223_{name}_b{b}_{typ}.json'
        if not p.exists():continue
        record=json.loads(p.read_text())
        best=record['best']; prov=record['provenance']; info=json.loads(Path(str(pre)+'.json').read_text())
        cls=info['classes'][str(b)]
        if not best['certified'] or not arb(best['F_str'])<1:raise RuntimeError('strict failure '+str(p))
        for suff,field in ((f'_b{b}_mid.npy','mid_sha256'),(f'_b{b}_rad.npy','rad_sha256'),('.json','build_json_sha256')):
            if sha(str(pre)+suff)!=prov[field]:raise RuntimeError('actual provenance mismatch')
        if typ=='dom':
            if best['count']!=3:raise RuntimeError('orbit count mismatch')
        else:
            if best['count_in_disc']!=1 or Q(best['r'])!=Q(1,10**7):raise RuntimeError('disc count mismatch')
            up=Q.from_float(best['abs_upper']);lo=Q.from_float(best['abs_lower'])
            lim={'2:1':Q('1.28359524'),'0:1':Q('1.2624308'),'1:3':Q('1.2837144')}[cls]
            if up>lim:raise RuntimeError('upper widened '+str(p))
            if cls=='2:1' and lo<Q('1.28359503'):raise RuntimeError('lower widened '+str(p))
        print(str(p.name),cls,typ,best['F_str'],best.get('abs_lower'),best.get('abs_upper'));done+=1
print('strict count/disc receipts',done,'of 12')
