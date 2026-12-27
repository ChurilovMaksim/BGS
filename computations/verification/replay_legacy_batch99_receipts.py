#!/usr/bin/env python3
"""Check exact archived scalar certificates and independent draft guards.

The raw array runs have separate source/metadata receipts. Rechecking scalar
bounds from archived norm receipts is not regenerating the underlying matrices.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from fractions import Fraction as Q
import hashlib,json,os,re,subprocess,sys
ROOT=Path(__file__).resolve().parents[2]
A=ROOT/'record/audits/legacy_batch99_20261227'
E=ROOT/'evidence/executions/20261227/legacy_batch99'
def read(p):return json.loads(p.read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def upper(s):
    if s.startswith('['):
        x,y=re.fullmatch(r'\[([^ ]+)\s*\+/-\s*([^ ]+)\]',s).groups()
        assert Q(y)>=0
        return Q(x)+Q(y)
    return Q(s)
def gitblob(p):
    b=p.read_bytes()
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
env=os.environ.copy()
env.pop('PYTHONOPTIMIZE',None)
env.update(PYTHONDONTWRITEBYTECODE='1',OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1')
seen=set()
for v in read(A/'pinned_drafts.json')['items']:
    ids=set(v['ids']);assert len(ids)==len(v['ids']) and not seen&ids;seen|=ids
    f=ROOT/v['script'];assert f.is_relative_to(E)
    r=subprocess.run([sys.executable,str(f)],cwd=f.parent,env=env,check=True,capture_output=True,text=True,timeout=300)
    print(v['pull_request'],len(ids),r.stdout.strip().splitlines()[-1])
    if v['pull_request']==551:
        blobs={line.split()[-1].split('/')[-1]:line.split()[2] for line in (ROOT/v['pinned_source_blobs']).read_text().splitlines()}
        for s in f.parent.glob('verify*.py'):
            assert gitblob(s)==blobs[s.name],s
assert len(seen)==22
p=E/'trace173-progress';d=read(p/'snapshot.json')
assert d['expected_intervals']==93 and d['completed_intervals']==len(d['rows'])<93
for i,r in enumerate(d['rows']):
    assert i==r['interval_index']
    f=p/f'hardened_{i:03}.json';assert sha(f)==r['sha256']
    c=read(f);assert c['idx']==i and len(c['subcases'])==4 and {a['a'] for a in c['subcases']}==set(range(4))
    assert all(a['valid'] is True and 0<=a['rho']<1 and a['C']>=0 for a in c['subcases'])
    assert c['rho_padded']>max(a['rho'] for a in c['subcases']) and c['C_padded']>max(a['C'] for a in c['subcases'])
print('TRACE173 partial 4-subcase interval receipt census',d['completed_intervals'],'/ 93')
p=E/'spectrum-progress';m=read(p/'manifest.json');meta=read(p/'build_metadata_index.json')
sqrt2=Q(14142135623731,10**13);assert sqrt2**2>2
tight=read(p/'tightened_existing.json');full=read(p/'trace223_full_manifest.json')
assert set(tight)==set(m['223_rest'])
assert full['census']=={'rest':122,'dom':6,'disc':6}
assert len(full['certificates'])==134
for cat in ('223_rest','208_rest'):
    for key,v in m[cat].items():
        f=p/v['fresh_file'];assert sha(f)==v['fresh_certificate_sha256'];c=read(f)
        assert c['certified'] and c['version']=='rest-dyadic-v1'
        b=c['sector'];D=c['D'];pr=c['provenance']; md=meta[c['prefix']];bf=p/md['path']
        assert sha(bf)==md['sha256']==pr['build_json_sha256']
        info=read(bf);u=Q(1,2**53);g=sqrt2*(2*D+2)*u/(1-(2*D+2)*u)
        e=Q(0);A0={};fro=s=old=None
        for row in c['logs']:
            k=row['k']
            if old is not None:
                assert k==2*old;e=2*s*e+e**2+g*fro**2+Q(64*D*D,2**1022)
            else:assert k==1
            fro=upper(row['fro']);s=upper(row['midpoint_spectral']);assert min(fro,s)>=0
            A0[k]=s+e;old=k
        def decision(n,R):
            N=[Q(1)]
            for j in range(1,n+1):
                vals=([A0[j]] if j in A0 else [])+[N[k]*N[j-k] for k in range(1,j)]
                N.append(min(vals))
            t=N[n]/R**n;assert t<1
            sy=sum(N[k]/R**(k+1) for k in range(n))/(1-t)
            pad=1+Q(1,2**40)
            X=Q.from_float(float(info['Xnorm']))*pad
            pert=sum(Q.from_float(float(info[k]))*pad for k in ('delta1','delta2','Delta'))+upper(c['epsA'])
            F=pert*((sy+1/R)*(1+X/R)+1/R)
            assert F<1,(key,float(F))
        decision(c['p'],Q(c['R']))
        if cat=='223_rest':
            row=full['certificates'][key]
            assert row['fresh_result_sha256']==v['fresh_certificate_sha256']
            assert row['fresh_mid_sha256']==pr['mid_sha256'] and row['fresh_rad_sha256']==pr['rad_sha256']
            assert row['tight_R']==tight[key]['R'] and row['tight_p']==tight[key]['p']
            assert row['kind']=='rest'
            decision(row['tight_p'],Q(row['tight_R']))
    print(cat,'strict rational scalar redecisions from archived fresh norm receipts',len(m[cat]))
assert m['expected_223_rest_count']==m['actual_223_rest_count']==len(m['223_rest'])==122
from collections import Counter
kinds=Counter(r['kind'] for r in full['certificates'].values());assert kinds==Counter(rest=122,dom=6,disc=6)
assert {f.stem for f in (ROOT/'computations/verification/lineJ/logs/cert').glob('*.json') if f.stem.rsplit('_',1)[-1] in ('rest','dom','disc')}==set(full['certificates'])
for key,v in full['certificates'].items():
    if v['kind']=='rest':continue
    c=read(p/v['fresh_result_name'])
    assert sha(p/v['fresh_result_name'])==v['fresh_result_sha256']
    pr=c['provenance'];assert pr['mid_sha256']==v['fresh_mid_sha256'] and pr['rad_sha256']==v['fresh_rad_sha256']
    assert pr['build_json_sha256']==v['fresh_build_json_sha256']==full['builders'][v['family']]['fresh_metadata_sha256']
    b=c['best'];assert b['certified'] is True and upper(b['F_str'])<1 and b['count' if v['kind']=='dom' else 'count_in_disc']==(3 if v['kind']=='dom' else 1)
    if v['kind']=='disc':
        assert Q(b['r'])==Q('1e-7')
        assert b['abs_upper']<= {'2:1':1.28359524,'0:1':1.2624308,'1:3':1.2837144}[v['class']]
        if v['class']=='2:1':assert b['abs_lower']>=1.2835950326
print('TRACE223: 6 count3 and 6 disc1 strict archived fresh receipts; 122 common and tightened strict radii redecided.')
script=p/'tightened_225_portable.py'
r=subprocess.run([sys.executable,str(script)],cwd=p,env=env,check=True,capture_output=True,text=True,timeout=300)
print(r.stdout.strip().splitlines()[-1])
print('PASS: scope-limited numerical receipt checks; underlying raw matrix generation and contour evaluation separately reproduced by portable run, not this driver.')
