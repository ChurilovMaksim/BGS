if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from collections import Counter,defaultdict
from pathlib import Path
from itertools import product
from math import gcd
import sympy as S
import json
root=(Path(__file__).resolve().parents[2]/'computations/verification/lineJ')
J=root/'J3'
# Scalar reconstruction of all 576 archived rest certificates, padded beyond author's float padding.
reps=json.loads((J/'logs/blocks16_reps.json').read_text())['members']
case=defaultdict(list)
for r,z in reps.items():
 for name,blk in z:case[name].append(int(r))
assert len(case)==16 and all(len(v)==8 for v in case.values())
pad=1+F(1,2**35)
U=lambda x:F(str(x))*pad
data={}; count=0
for r in range(32):
 for T in 'VE':
  for kind,labels in [('u',[0]),('t',list(range(8)))]:
   B=json.loads((J/f'data/cert/{T}_r{r}_{kind}.json').read_text())
   for l in labels:
    d=json.loads((J/f'logs/cert/{T}_r{r}_{kind}_b{l}_rest.json').read_text())
    assert d['certified'] and d['mode']=='rest'
    R=F(d['R']); SY=U(d['SY_R']); Xn=U(B['Xnorm']);FF=U(d['F_R2'])
    assert FF<1 and F(d['kappa_str'])==1
    full=(SY+1/R)*(1+Xn/R)+1/R
    C=U(B['trace_norm'])*full/(2*(1-FF))
    data[(r,T,kind,l)]=(R,C);count+=1
assert count==576
Ru=max(R for (r,T,k,l),(R,C) in data.items() if k=='u')
Rt=max(R for (r,T,k,l),(R,C) in data.items() if k=='t')
assert Ru==F('1.6677') and Rt==F('1.2587')
xi=F('2.4586893'); assert Ru*Rt<F('2.0992') and Rt*Rt<F('1.5844') and Ru*Rt/xi<F('.8538') and Rt*Rt/xi<F('.6444')
print('archived spectral scalar rows',count,'cross,square rates',float(Ru*Rt),float(Rt*Rt))
# normalized upper bounds, enough to show all m residue classes beyond thresholds via monotonicity
def normE(m):
 ans=F(0)
 for a in ['2','-2']:
  k=f'{(m-3)%48+3},{a}'; rr=case[k]
  Z=sum(C*(R/xi)**m for r in rr for T in 'VE' for R,C in [data[(r,T,'u',0)]])
  Zh=sum(C*R**m for r in rr for T in 'VE' for l in range(8) for R,C in [data[(r,T,'t',l)]])
  ans+=2*Z*Zh*F(36,49)+6*(F(6,7)*Zh)**2/xi**m
 return ans
# avoid gigantic sums repeated, compute normalized via fixed point ceilings rational to 1e-24 per add
# exact fractions denominators rates terminating decimals can be big but modest.
Km=F('0.009975')
for m0,inh in [(213,False),(243,True)]:
 vals=[]
 for m in range(m0,m0+48,6):
  v=normE(m)
  if inh:v*=1+F('0.882')*m  # ln(lambda)/2 = ln(1+sqrt2)<.882
  vals.append(v)
 assert max(vals)<F('.01')*Km/2
 print('stronger smaller Kmin scalar normalized upper',m0,inh,float(max(vals)),float(F('.01')*Km/2))
# 228/229 exact histogram version of CRT weight inheritance
def pair(m):
 h,y=1,0
 for _ in range(m):h,y=h+2*y,h+y
 return h,y
def prime_count(h,d,nu):
 return [j for j in range(d) if gcd(j,d)==1 and gcd(nu+(2*h//d)*j,2*h)==1]
def nu0(h,a,b):
 n=(a//2*pow(b//2,-1,h))%h
 return n if n%2 else n+h
cases=0
for m,c,e in [(15,7,31),(15,7,41),(33,7,23),(21,7,1673),(15,31,41),(21,49,1673),(15,41,31),(15,217,41)]:
 h,y=pair(m);d=c*e
 if h%d or gcd(c,e)!=1:continue
 for a,b in [(2,8),(-2,8),(2,16),(-2,16)]:
  nu=nu0(h,a,b); Jc=prime_count(h,c,nu);Jd=prime_count(h,d,nu)
  inv_e=pow(e,-1,c)
  freq=Counter(inv_e*j%c for j in Jd)
  n_e=len([j for j in range(e) if gcd(j,e)==1 and all((nu+(2*h//d)*j)%p!=0 for p in S.factorint(e) if S.factorint(h)[p]==S.factorint(d)[p])])
  assert freq==Counter({j:n_e for j in Jc})
  for q in [0,1,2,3,4,5,7,11,13,17]:
   # W_d of beta=e beta' is d^-2 times exp phase e^2*N(beta')/(d*t_d)
   # map exponents mod c: e*N*inv(t_d mod c).
   Hd=Counter(e*q*pow(j*y,-1,c)%c for j in Jd)
   Hc=Counter(q*pow(j*y,-1,c)%c for j in Jc)
   assert Hd==Counter({j:n_e*x for j,x in Hc.items()})
   cases+=1
print('CRT exact inheritance histograms',cases)
# prime missing label and sign of complete nonisotropic sum
cases=0
for m in [9,15,21,33]:
 h,y=pair(m)
 for q in S.factorint(h):
  if q>300:continue
  for a,b in [(2,8),(-2,8),(2,16),(-2,16)]:
   Js=prime_count(h,q,nu0(h,a,b)); Ts={j*y%q for j in Js}
   assert len(Ts)==(q-2 if h%(q*q) else q-1)
   for norm in range(q):
    hist=Counter(norm*pow(t,-1,q)%q for t in Ts)
    if norm==0:assert hist==Counter({0:len(Ts)})
    else:
     if h%(q*q):
      bad=next(iter(set(range(1,q))-Ts));miss=norm*pow(bad,-1,q)%q
      assert hist==Counter({i:1 for i in range(1,q) if i!=miss})
     else:
      assert hist==Counter({i:1 for i in range(1,q)}) # sum=-1, not +1
    cases+=1
print('prime label/complete-sum histograms',cases)
# rank checks primes and powers
def mul(a,b,q):return ((a[0]*b[0]+2*a[1]*b[1])%q,(a[0]*b[1]+a[1]*b[0])%q)
def order(q):
 a=(1,0)
 for i in range(1,2*q*q+1):
  a=mul(a,(3,2),q)
  if a==(1,0):return i
 raise AssertionError(q)
assert order(49)==21
checks=0
for q in list(S.primerange(3,300)):
 r=order(q)
 for m in range(1,100,2):
  h,_=pair(m);assert (h%q==0)==(m%r==0);checks+=1
 if r%2 and S.isprime(r):assert q%(2*r)==1
for p in S.primerange(3,100):
 if p==7:continue
 h,_=pair(3*p);assert h%49!=0
print('prime rank checks',checks,'ord49',order(49))
# rational angle exclusion
lo,hi=F('0.88797590'),F('0.88797627')
for b in range(1,1339):
 a=(lo*b).__ceil__();assert F(a,b)>hi
assert lo<=F(1189,1339)<=hi
print('exact rational denominator exclusion 1..1338; 1189/1339 in interval')
