#!/usr/bin/env python3
"""Independent exact rational decisions of freshly generated certificate data."""
if not __debug__:raise RuntimeError('Verification requires assertions; run without -O/-OO')
import argparse,json,math
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
from flint import arb,ctx
from run223 import expected,verify_pins,checked_builder,same_parameters,sha,SOURCES
ctx.prec=160
C=Q(14142135623731,10**13); assert C*C>2
PAD=1+Q(1,2**40)
def upper(s):
    x=arb(s).upper()
    if not x.is_exact():raise RuntimeError('nonexact outward end')
    m,e=x.man_exp();return Q(int(m))*Q(2)**int(e)
def up(x):return Q.from_float(float(x))*PAD
def lo(x):return Q.from_float(float(x))/PAD
def realq(x):return Q.from_float(float(x))
def dec(q):return format(float(q),'.17g')
def inferred(anchors,p):
    N=[Q(1)]
    for j in range(1,p+1):
        vals=([anchors[j]] if j in anchors else [])+[N[i]*N[j-i] for i in range(1,j)]
        N.append(min(vals))
    return N
def rest_bounds(d,info):
    D=d['D'];u=Q(1,2**53);g=C*(2*D+2)*u/(1-(2*D+2)*u)
    e=Q(0);A={};f=s=None;old=None
    for row in d['logs']:
        k=row['k']
        if old:
            assert k==old*2
            e=2*s*e+e*e+g*f*f+Q(64*D*D,2**1022)
        else:assert k==1
        f=upper(row['fro']);s=upper(row['midpoint_spectral'])
        assert f>=0 and s>=0
        A[k]=s+e;old=k
    assert old<=d['max_power'] and d['p']<=old
    N=inferred(A,old)
    pert=sum(up(info[k]) for k in ('delta1','delta2','Delta'))+upper(d['epsA'])
    X=up(info['Xnorm'])
    assert pert>=0 and X>=0
    return N,pert,X
def restF(N,pert,X,R,p):
    assert R>0 and 1<=p<len(N)
    t=N[p]/R**p
    if t>=1:return None
    sy=sum(N[j]/R**(j+1) for j in range(p))/(1-t)
    return pert*((sy+1/R)*(1+X/R)+1/R)
def tighten(N,pert,X,upper_R):
    # Search decimal grid for any radius with stronger than needed margin .95.
    # Monotone in R on the domain t<1. At final point recheck exactly.
    hi=int(upper_R*10000);lo=1
    def find(r):
        R=Q(r,10000)
        best=None
        for p in range(1,len(N)):
            F=restF(N,pert,X,R,p)
            if F is not None and F<Q('.95') and (best is None or F<best[0]):best=(F,p)
        return best
    if find(hi) is None:raise RuntimeError('strong margin at common radius missing; cannot tighten')
    while hi-lo>1:
        mid=(lo+hi)//2
        if find(mid):hi=mid
        else:lo=mid
    f,p=find(hi);assert f<1
    den=10**12;num=(f.numerator*den+f.denominator-1)//f.denominator
    return {'R':f'{hi//10000}.{hi%10000:04d}','p':p,'F_upper_rational':f'{num}/{den}','F_display':dec(f)}
def count_disc(d,info,mode,b,cls):
    B=d['best'];g=B['grid'];assert B['certified']
    kap=up(d['kappa']);pert=sum(up(info[k]) for k in ('delta1','delta2','Delta'))+up(d['epsA'])+kap*(up(d['epsH'])+up(d['b21']))
    X=up(info['Xnorm']);R=lo(g['zmin']) if mode=='disc' else Q(B['R'])
    H=up(g['hg']);assert 0<=H<1 and R>0
    core=up(g['gmax'])/(1-H)
    F=pert*((kap*core+1/R)*(1+X/R)+1/R)
    assert F<1 and arb(B['F_str'])<1
    if mode=='dom':
        assert B['count']==3 and Q(B['R'])=={'2:1':Q('.8'),'0:1':Q('.9'),'1:3':Q('1')}[cls]
    else:
        x,y=map(realq,B['center']);r=Q(B['r']);z=x*x+y*y
        scale=10**50;t=math.isqrt(z.numerator*scale*scale//z.denominator);a0=Q(t,scale);a1=a0+Q(1,scale)
        assert B['count_in_disc']==1 and r==Q('1e-7')
        assert a1+r <= {'2:1':Q('1.28359524'),'0:1':Q('1.2624308'),'1:3':Q('1.2837144')}[cls]
        if cls=='2:1':assert a0-r>=Q('1.28359503')
    return F
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',required=True,type=Path);ap.add_argument('--work',required=True,type=Path)
    ns=ap.parse_args();repo=ns.repo.resolve();work=ns.work.resolve();pins=verify_pins(repo)
    keys=expected();actual={x.stem for x in (work/'cert').glob('*.json')}
    if actual!=set(keys):raise RuntimeError(f'incomplete or extra corpus: missing {set(keys)-actual}, extra {actual-set(keys)}')
    count=Counter(); records={};tight={};builders={}; worst={}
    for key,(fam,b,mode,typ,a,s) in sorted(keys.items()):
        pre=work/'raw'/fam
        meta=pre.with_suffix('.json');info=json.loads(meta.read_text());orig=checked_builder(repo,fam);same_parameters(info,orig)
        if info['provenance']['code_sha256']!=pins[SOURCES['certG_build_sector.py']] or info['provenance']['gstates_sector_sha256']!=pins[SOURCES['gstates_sector.py']]:raise RuntimeError('fresh builder provenance mismatch')
        builders[fam]={'parameters':info,'metadata_sha256':sha(meta)}
        path=work/'cert'/f'{key}.json';d=json.loads(path.read_text());prov=d['provenance']
        if d['sector']!=b or d['D']!=info['D']:raise RuntimeError('wrong block/dimension '+key)
        hashes={k:sha(Path(str(pre)+suff)) for suff,k in ((f'_b{b}_mid.npy','mid_sha256'),(f'_b{b}_rad.npy','rad_sha256'),('.json','build_json_sha256'))}
        if any(prov[k]!=v for k,v in hashes.items()):raise RuntimeError('input hash mismatch '+key)
        if mode=='rest':
            if prov['code_sha256']!=sha(Path(__file__).resolve().parent/'rest_dyadic.py'):raise RuntimeError('fresh verifier code hash mismatch')
            assert d['certified'];R=Q(d['R']);common=Q('1.247') if typ=='V' else Q('.45')
            assert R<=common
            N,pert,X=rest_bounds(d,info);F=restF(N,pert,X,R,d['p']);assert F is not None and F<1 and arb(d['F_R2_str'])<1
            tight[key]=tighten(N,pert,X,common)
        else:
            orig_code='rig_dom3b.py' if mode=='dom' else 'rig_disc.py'
            if prov['code_sha256']!=pins[SOURCES[orig_code]]:raise RuntimeError('actual count/disc code SHA mismatch')
            F=count_disc(d,info,mode,b,info['classes'][str(b)])
        count[mode]+=1;worst[mode]=max(worst.get(mode,Q(0)),F)
        records[key]={'raw_sha256':hashes,'fresh_certificate_sha256':sha(path),'strict_F_display':dec(F),'provenance':prov,'class':info['classes'][str(b)]}
        print(key,'strict independent F',dec(F),flush=True)
    assert count==Counter(rest=122,dom=6,disc=6) and len(tight)==122 and len(builders)==16
    (work/'tightened_radii.json').write_text(json.dumps(tight,indent=2))
    (work/'manifest.json').write_text(json.dumps({'census':dict(count),'builders':builders,'certs':records,'tightened_radii':tight,'worst_F_display':{k:dec(v) for k,v in worst.items()}},indent=2))
    print('STRICT FULL CENSUS',dict(count),'worst', {k:dec(v) for k,v in worst.items()})
if __name__=='__main__':main()
