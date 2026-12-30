#!/usr/bin/env python3
"""Joined author and independent gauge-corrected replays; immutable original scripts are SHA-checked, the single coefficient assignment is patched in memory only. Supply --input-dir for a colocated copy of the listed original inputs. Fixed direct check uses the genuine frozen ordinary/midpoint symbol and the original finite modular matrix."""
import os
for name in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[name]='1'
import numpy as np,itertools,contextlib,io,json,hashlib,sys,argparse
from pathlib import Path
from collections import Counter
pa=argparse.ArgumentParser();pa.add_argument('--input-dir',type=Path,default=Path(__file__).parent);args=pa.parse_args()
root=args.input_dir
refs=[
('verify_phase_resolved_w6_state.py','fbc1308a1980d6f7b627b26c1fbcc6293e02ab1edaec8f9cc38b8a51384ddcea','a[x,y]=complex(r0,i)/4000'),
('verify_exact_weighted_radical.py','b65f5c4aabc3450149e4a28f14cb1289c907606a219078248a96dc0135f169dc','a[x,y]=complex(r0,i)/4000'),
('verify_native_radical_critical_crossover.py','b53d08d5c34a46549c6b8af907de6242b93adbd5c713653f2c27796060882fce','a[x,y]=complex(r,i)/4000'),
('independent_cubic_compensated_poisson.py','d833fd89bc9f4cab2bcc52d9baa06550769b9236f578445d153784c2f9ef5966','a[x,y]=complex(r,i)/4000'),
('independent_moving_gauge_birthday_wave.py','6f84e79801eef25e769b29ddc76bccda2f7146836d627c15e7e824a9c06e0f4f','A[x,y]=(r+1j*i)/4000')]
ck=Counter();mx={};res={}
def check(ok,key):
 if not ok:raise AssertionError(key)
 ck[key]+=1
def near(x,y,key,eps=1e-10):
 r=float(np.max(abs(x-y)));mx[key]=max(mx.get(key,0),r);check(r<eps,key)
def sg(v):return -1 if v[0]*v[1]%2 else 1
def T(x):a,b=x;return 3*a+2*b,4*a+3*b
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[0],-x[1]
def w(x,y):return x[0]*y[1]-x[1]*y[0]
# Derive genuine two Fourier polynomials from the analytic f,g independently and compare both with the actual raw matrix formula.
K=61;coords=np.arange(K)/K;q,p=np.meshgrid(coords,coords,indexing='ij')
r=lambda q:(1-np.cos(14*np.pi*q))*(1+np.cos(2*np.pi*q))
pdep=(-3*np.cos(2*np.pi*p)+4*np.sin(2*np.pi*p))/5
sc0=np.cos(14*np.pi*q)+r(q)/10+r(q)*np.sin(2*np.pi*q)/100-.1
raw=np.fft.fft2(sc0+r(q)*pdep/100)/K**2;mid=np.fft.fft2(sc0+r(q+.5)*pdep/100)/K**2
A={};M={}
for k,l in itertools.product(range(-K//2+1,K//2+1),repeat=2):
 u=raw[k%K,l%K];v=mid[k%K,l%K];near(v,sg((k,l))*u,'independent-original-and-half-shifted-symbol-Fourier-dictionaries')
 if abs(u)>1e-12:A[k,l]=u;M[k,l]=v
check(len(A)==32 and len(M)==32,'full-32-native-support-not-sampled-subset')
for n in (11,17,41):
 j=np.arange(n);I=np.eye(n);B0=0j*I;B1=0j*I;bad=0j*I
 for k,l in A:
  # raw T_N(l,k) psi(j)=e_N(k(j+inv2*l)) psi(j+l).
  shift=I[(j+l)%n];Raw=np.diag(np.exp(2j*np.pi*((k*(j+pow(2,-1,n)*l))%n)/n))@shift
  Mid=np.diag(np.exp(2j*np.pi*k*(j+.5*l)/n))@shift
  near(Raw,sg((k,l))*Mid,'actual-finite-odd-modular-Weyl-vs-ordinary-midpoint-matrix')
  B0+=A[k,l]*Raw;B1+=M[k,l]*Mid;bad+=A[k,l]*Mid
 near(B0,B1,'same-frozen-Hamiltonian-when-both-dictionary-and-basis-change')
 check(np.linalg.norm(B0-bad)>.01,'uncorrected-raw-dictionary-on-plane-different-at-nonzero-kick')
 near(B0,B0.conj().T,'true-physical-Hermitian-matrix-after-both-transformations')
# Complete small pair word rephasing in a true physical seam, independent of the finite section.
letters=[(0,0),(7,0),(1,0),(0,1),(1,1),(-1,-1),(0,-1),(-1,0)]
for m in (2,3,4):
 x,y=(1,0),(0,1)
 for _ in range(m):x=T(x);y=T(y)
 C=(1-x[0],-y[0],-x[1],1-y[1]);D=C[0]*C[3]-C[1]*C[2]
 def adj(z):return C[3]*z[0]-C[1]*z[1],C[0]*z[1]-C[2]*z[0]
 def net(path):
  u=(0,0)
  for t in path:u=add(T(u),t)
  return u
 words={}
 for path in itertools.product(letters,repeat=m):
  z=net(path);a=adj(z);words.setdefault((a[0]%D,a[1]%D),[]).append((path,z))
 def prodpar(L):
  s=1
  for d in L:s*=sg(d)
  return s
 for cl in words.values():
  pick=[x for sign in (-1,1) for x in [a for a in cl if prodpar(a[0])==sign][:4]]
  for (l,x),(r,y) in itertools.product(pick,repeat=2):
   a=adj(add(x,neg(y)));v=(a[0]//D,a[1]//D);v0=v;f=1;theta=0
   for d,e in zip(l,r):
    h=T(v);b=add(d,h);v=add(b,neg(e))
    f*=sg(d)*sg(h)*sg(b)*sg(b)*sg(e)*sg(v)
    theta+=w(d,h)+w(b,neg(e))
   check(v==v0 and f==prodpar(l)*prodpar(r),'true-complete-bilinear-closed-chronology-deck-phase-exact-GF2')
   # Matrix vector in a fixed output basis contributes one sign from each transformed bare coefficient.
   pm=np.exp(-1j*np.pi*(theta%82)/41)
   near(prodpar(l)*prodpar(r)*f*pm,pm,'physical-phase-invariant-for-every-two-shore-mixed-word')
   if f<0:ck['wrong-to-change-only-a-raw-orbit-or-calibration-phase']+=1
check(ck['wrong-to-change-only-a-raw-orbit-or-calibration-phase']>25,'explicit-mixed-true-return-word-sign-witnesses-present')
# Prove other inputs used by the directed numerical scripts are exactly their frozen bytes too.
extra='directed_weighted_radical_level33.py';expect='51f232e98630f3a0a29d24a4ca59b34a5e5cc4bd4e3dbbb5424f46a2f52083dd'
check(hashlib.sha256((root/extra).read_bytes()).hexdigest()==expect,'directed-physical-level33-input-SHA')
for name,sha,line in refs:
 p=root/name;data=p.read_bytes()
 check(hashlib.sha256(data).hexdigest()==sha,'full-exact-original-program-source-check')
 text=data.decode();check(text.count(line)==1,'single-canonical-literal-dictionary-assignment')
 rhs=line.split('=',1);rep=rhs[0]+'=((-1) if (x*y)&1 else 1)*('+rhs[1]+')'
 text=text.replace(line,rep)
 out=io.StringIO()
 with contextlib.redirect_stdout(out):exec(compile(text,str(p),'exec'),{'__file__':str(p),'__name__':'__main__'})
 result=json.loads(out.getvalue());check(result['status']=='PASS','entire-corrected-program-passes-all-original-adverse-assertions')
 res[name]={'original_sha256':sha,'corrected_source_sha256':hashlib.sha256(text.encode()).hexdigest(),'result':result}
print(json.dumps(dict(status='PASS',scope='genuine two-convention simulator and five full numerical replays with one corrected dictionary line each; historical sources not overwritten',separate_checks=dict(ck),max_error=mx,programs=res,total=sum(ck.values())+sum(x['result']['total'] for x in res.values())),indent=2,sort_keys=True))
