#!/usr/bin/env python3
"""Independent exact fusion incidence algebra with direct orbit counts; analytic zeros controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if not __debug__: raise SystemExit('REFUSED: assertions disabled')
from itertools import permutations,combinations
from functools import lru_cache
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import comb,prod,atan,pi,cos,sin,cosh,sinh,exp,log,sqrt
import json

def canon(a):
 c={};return tuple(c.setdefault(x,len(c)) for x in a)
def typ(p):
 seen=set();c=[]
 for i in range(len(p)):
  if i in seen:continue
  q=0
  while i not in seen:seen.add(i);i=p[i];q+=1
  c.append(q)
 return tuple(sorted(c))
def folds(k):
 ans=Counter()
 for z in permutations(range(1,k)):
  z=(0,)+z;p=[0]*k
  for i,a in enumerate(z):p[a]=(z[(i+1)%k]-1)%k
  ans[typ(p)]+=1
 return ans
@lru_cache(None)
def restrict_orbit(shape,r):
 color=tuple(i for i,s in enumerate(shape) for _ in range(s));n=len(color);count=Counter(canon(color[x] for x in ordered) for ordered in permutations(range(n),r));d=sum(count.values());return {a:F(v,d) for a,v in count.items()}
def follow(v,ind):return canon(ind[x] for x in v)
@lru_cache(None)
def elementary(k,r):
 v=tuple(range(r));out=Counter({v:F(comb(k,2)-comb(r,2),comb(k,2))});
 for i,j in combinations(v,2):out[tuple(canon(i if x==j else x for x in v))]+=F(1,comb(k,2))
 return out

def apply(row,K):
 out=defaultdict(F)
 for v,q in row.items():
  for w,h in K[max(v)+1].items():out[follow(v,w)]+=q*h
 return dict(out)

def check():
 count=Counter();sample=[]
 for k in range(2,7):
  sh=folds(k);count['explicit_long_classes']+=sum(sh.values());K={r:elementary(k,r) for r in range(1,k+1)}
  for N in (2,3,7,17,41):
   mass={l:c*N**len(l) for l,c in sh.items()};A=sum(mass.values());pr={l:F(v,A) for l,v in mass.items()};D=Counter();T={};bad=F(0)
   for l,x in pr.items():
    D[k-len(l)]+=x
    if max(l)>=3:bad+=x
   ec=sum(q*c for c,q in D.items()); clash=sum(q*(min(F(1),F(2*c*(c-1),k-1))) for c,q in D.items());
   for r in range(1,k+1):
    law=defaultdict(F)
    for l,P in pr.items():
     for m,b in restrict_orbit(l,r).items():law[m]+=P*b
    assert sum(law.values())==1;T[r]=dict(law);count['exact_order_specific_transition_rows']+=1
   for r in range(1,k+1):
    disc=tuple(range(r));t=defaultdict(F);row={disc:F(1)}
    for d in range(k):
     for q,v in row.items():t[q]+=v*D[d]
     row=apply(row,K)
    tv=sum(abs(t.get(a,0)-T[r].get(a,0)) for a in set(t)|set(T[r]));assert tv<=2*(bad+clash);count['exact_operator_coupling_rows']+=1
    # The row of the inverse on the full partition lattice, without full dense matrices.
    leaves=set(T[r]);front={disc};allset=set()
    while front:
     allset|=front;front={follow(v,ind) for v in front for ind in T[max(v)+1]}-allset
    resp=defaultdict(F,{disc:F(1)});inv={}
    for v in sorted(allset,key=lambda w:-len(set(w))):
     if not resp[v]:continue
     j=len(set(v));diag=T[j][tuple(range(j))];assert diag>=F(N**k,A)>0
     inv[v]=resp[v]/diag
     for ind,b in T[j].items():resp[follow(v,ind)]-=inv[v]*b
    assert not any(resp.values());recomp=apply(inv,T);assert recomp[disc]==1 and all(v==0 for q,v in recomp.items() if q!=disc);nrm=sum(abs(v) for v in inv.values());assert nrm>=1;count['full_lattice_inverse_rows']+=1
    if r==k and k==6:sample.append((N,float(nrm)))
    for z in (F(-1,4),F(-2,3),F(1,2),F(9,10)):
     d=k-r;gz=sum(z**s*p for s,p in D.items());incr=sum(p*z**(r-len(set(v))) for v,p in T[r].items());assert abs(z**d*(incr-gz))<=4*abs(z)**d*d*ec/k;count['graded_approximate_eigenvector_coordinates']+=1
   # Compare exact numerator of deficiency polynomial with alternate elementary-symmetric coefficients.
   pp=[1]
   for j in range(1,k+1):pp=[a+b for a,b in zip(pp+[0],[0]+[j*f for f in pp])]
   top=[F(2*pp[m],N**m) if m%2 else F(0) for m in range(1,k+1)];d0=sum(top);assert all(D[d]==top[d]/d0 for d in range(k));count['finite_polynomial_coefficient_identities']+=k
 # The finite critical roots are phase roots, not numerical cancellation in products.
 zeros=[]
 for m in (60,120,240,480):
  for x in (2.,3.,3.2,4.0,6.0):
   N=m*m;k=round(sqrt(2*x*N));pha=lambda y:sum(atan(j*y/N) for j in range(1,k+1));
   if pha(1)<=pi:continue
   a=0.;b=1.
   for _ in range(68):
    c=(a+b)/2
    if pha(c)<pi:a=c
    else:b=c
   th=(a+b)/2;assert abs(pha(th)-pi)<4e-13 and abs(th-pi/x)<6/m;zeros.append((x,m,th));count['actual_finite_inside_unit_disk_roots']+=1
 # Evaluate reciprocal abs-sum by independent rational at z=0. Irreducible sin product gives alternating signs.
 co=[F(1)];fac=1
 for j in range(1,25):
  from math import factorial
  co.append(-sum(co[j-d]/factorial(2*d+1) for d in range(1,j+1)));assert co[j]*((-1)**j)>0
 for x in (.1,.6,1.3,1.8):
  num=sinh(x)/x*sum(abs(float(v))*x**(2*j) for j,v in enumerate(co));assert abs(num-sinh(x)/sin(x))<3e-10;count['reciprocal_coefficient_norm_controls']+=1
 print(json.dumps({'status':'PASS','checks':dict(count),'finite_full_lattice_inverse_norm_k6_by_N':sample,'first_last_phase_roots':[zeros[0],zeros[-1]],'scope':'independent finite controls; caller must separately check physical realization, exact hypothesis, asymptotics, and error norm'},indent=2,sort_keys=True))
if __name__=='__main__':check()
