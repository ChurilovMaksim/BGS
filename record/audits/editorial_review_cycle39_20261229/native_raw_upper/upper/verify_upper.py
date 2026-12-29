#!/usr/bin/env python3
from fractions import Fraction as Q
from pathlib import Path
from random import Random
import argparse,hashlib,json,subprocess
from cycle35_input import ck,gauge
from upper_rational import row,TV
R=Path(__file__).resolve().parent;O=R.parent/'outputs'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);repo=p.parse_args().repo.resolve()
# Required source identity and every member of all prerequisite sealed result packages.
M=json.loads((R/'source-scope-hashes.json').read_text());base=M['historical_baseline']
ck(subprocess.check_output(['git','-C',str(repo),'show','-s','--format=%T',base]).decode().strip()==M['historical_tree'],'historical baseline tree')
for f,d in M['historical_sources'].items():ck(hashlib.sha256(subprocess.check_output(['git','-C',str(repo),'show',base+':'+f])).hexdigest()==d,'historical source mismatch '+f)
for f,d in M['new_proof_sources'].items():ck((repo/f).is_file() and sha(repo/f)==d,'new proof source mismatch '+f)
for p,d,fname in [
 ('record/audits/editorial_review_cycle35_20261228/native_finite','d2c74d3d724785361a33ec578e6fe1f20d853fa40786e7cb0bf943190542c18a','agent-SHA256SUMS'),
 ('record/audits/editorial_review_cycle36_20261228/native_balanced','9856a833949dfe34186b3c82413009f1f505c867043a06b027591c10f149d76e','agent-SHA256SUMS'),
 ('record/audits/editorial_review_cycle37_20261229/native_raw','ae43e69a9673fb1ea2ad96b5439d59984b0a5415d74ad34271f6e34aa27eaef4','SHA256SUMS'),
 ('record/audits/editorial_review_cycle38_20261229/native_prefix','269d3fe23892de95ad0ed3fdf284d7de3967dec77dadcf79caa2eac68ef36022','SHA256SUMS')]:
 p=repo/p;ck((p/fname).is_file(),'required prerequisite archive missing '+str(p));ck(sha(p/fname)==d,'seal mismatch '+str(p))
 for line in (p/fname).read_text().splitlines():
  h,f=line.split(None,1);f=p/f.strip();ck(f.is_file() and sha(f)==h,'member mismatch '+str(f))
 if 'cycle37_' in str(p):raw=p
for f in ('cycle35_input.py','arb_input.py','raw_taylor.py'):ck((R/f).read_bytes()==(raw/f).read_bytes(),'cycle37 input mismatch '+f)
for f in ('upper-rational_O.json','upper-arb256.json','upper-arb384_O.json'):ck((O/f).read_bytes()==(O/'upper-rational.json').read_bytes(),'complete independent output mismatch '+f)
old=json.loads((raw/'outputs/raw.json').read_text());new=json.loads((O/'upper-rational.json').read_text())
for a,b in zip(old['levels'],new['levels'],strict=True):ck(a['n']==b['n'] and a['complete_upper_ceil_e12']>b['complete_upper_ceil_e12']>a['best_lower_floor_e12'],'strict improved upper, prior valid lower')
# Exact distributional decomposition controls.
a,c,b=Q(5,4),Q(3,2),Q(7,4)
def g(t,r):return max(Q(0),4-16*abs(t-c))**2*t**r

def fcoeff(center,r):
 v=[Q(0)]*r+[256*center*center,-512*center,Q(256)]
 return [v[i]*i*(i-1) for i in range(2,len(v))]
def fv(v,x):return sum((q*x**j for j,q in enumerate(v)),Q(0))
def intf(v,l,u,j):return sum((q*(u**(i+j+1)-l**(i+j+1))/(i+j+1) for i,q in enumerate(v)),Q(0))
variation=[];count=0;mass=0
for r in range(3):
 left=fcoeff(a,r);right=fcoeff(b,r);J=256*c**r
 # Polynomial g'' is nonnegative and increasing on both intervals (g'' for r0 constant).
 for v,l,u in [(left,a,c),(right,c,b)]:
  ck(fv(v,l)>=0 and all(fv([j*q for j,q in enumerate(v) if j],t)>=0 for t in (l,u)),'smooth derivative monotone')
 V=fv(left,a)+abs(fv(left,c)-fv(left,a))+abs(fv(right,c)-fv(left,c))+abs(fv(right,b)-fv(right,c))+fv(right,b)
 ck(V==TV[r],'exact smooth variation');variation.append(int(V))
 for N in (41,97,1681):
  h=Q(1,N);u0=5*N//4-2;u1=7*N//4+3;sm=[];at=[]
  for m in range(u0,u1+1):
   x=Q(m,N);s=Q(0)
   for v,l,u in [(left,a,c),(right,c,b)]:
    for lo,hi,k0,k1 in [(max(l,x-h),min(u,x),h-x,Q(1)),(max(l,x),min(u,x+h),h+x,Q(-1))]:
     if lo<hi:s+=k0*intf(v,lo,hi,0)+k1*intf(v,lo,hi,1)
   t=J*max(Q(0),h-abs(x-c));ck(g(x+h,r)-2*g(x,r)+g(x-h,r)==s-t,'exact atom-smooth convolution');sm.append(s);at.append(t);count+=1
  ck(sum(at)==h*J,'discrete atom absolute mass');ck(sum(abs(q-p) for p,q in zip(sm,sm[1:]))<=h*h*V,'smooth discrete total variation');mass+=2
# Exact inclusive symmetric occupancy and arbitrary suffix tests, independent toy comb construction.
rng=Random(391013);occ=0;weighted=0
for n in (1,2,3):
 N=41**n;T=5*41**(n-1);rho=Q(N,T);B=8*n+1;J=(T-1)//2;ds=[0]*T;ds[0]=1
 for j in range(n):
  for k in range(0,T,41**j):ds[k]+=8
 ck(sum(ds)==N and min(ds)==8 and max(ds)==B,'actual nested toy comb')
 p=[0]
 for x in ds*3:p.append(p[-1]+x)
 cases=((a,k) for a in range(T) for k in range(J+1)) if n<=2 else ((rng.randrange(T),rng.randrange(J+1)) for _ in range(5000))
 for a,k in cases:
  a+=T;v=p[a+k+1]-p[a-k]-ds[a%T];ck(v<=2*rho*k+B-8,'symmetric offcenter occupancy');occ+=1
 for _ in range(80):
  a=rng.randrange(T);j=rng.randrange(1,min(60,J)+1)
  for c0 in (Q(0),Q(1,4),Q(1,17)):
   f=[1/(Q(k)-c0)**2 for k in range(1,j+1)]
   ck(sum((ds[(a+k)%T]+ds[(a-k)%T])*t for k,t in zip(range(1,j+1),f))<=2*rho*sum(f)+(B-8)*f[0],'symmetric weighted control');weighted+=1
  s0=rng.randrange(1,J+1);j=min(60,J-s0+1);f=[1/Q(k*k) for k in range(1,j+1)]
  ck(sum((ds[(a+s0+k)%T]+ds[(a-s0-k)%T])*t for k,t in enumerate(f))<=2*rho*sum(f)+2*B*f[0],'arbitrary suffix weighted control');weighted+=1
# Guard altered regimes independently of optimized evaluation.
def bad(fn,needle):
 try:fn()
 except ArithmeticError as e:ck(needle in str(e),'wrong negative guard');return needle
 raise ArithmeticError('negative control accepted')
neg=[bad(lambda:gauge(32,tau=Q(1,10**79)),'literal pin'),bad(lambda:gauge(33,L=10**24,ratio=16),'gauge regime'),bad(lambda:gauge(32,L=10**40),'gauge regime')]
print(json.dumps({'archive_members_checked':True,'exact_atom_smooth_convolution_tests':count,'discrete_variation_mass_controls':mass,'smooth_variations':variation,'symmetric_occupancy_tests':occ,'weighted_row_tests':weighted,'negative_controls':neg,'independent_upper_outputs_byte_identical':True,'prior_lower_intact':True},sort_keys=True,indent=2))
