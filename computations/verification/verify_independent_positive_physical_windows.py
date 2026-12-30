#!/usr/bin/env python3
"""Independent Sobolev/inclusion-exclusion, rational noncommuting full-band and counterexample controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import sys,math,json
if not __debug__:raise SystemExit("refuses disabled assertions")
from fractions import Fraction as F
from collections import Counter,defaultdict
import mpmath as mp
from itertools import product
mp.mp.dps=71
C=Counter()
def K(u):
    # centered unit-width sum of 4 iid uniforms has cubic density; use direct simplex inclusion-exclusion, not the radial formula.
    return sum((-1)**j*math.comb(4,j)*max(F(0),u+2-j)**3 for j in range(5))/4
def window(u):
    return (K(u)-12*K(u/2)+32*K(u/4))/21
def qmp(v):return mp.mpf(v.numerator)/int(v.denominator) if isinstance(v,F) else mp.mpf(v)
for d in range(1,63):
    for k in range(-2*d-1,2*d+2):
        u=F(k,d)
        assert K(u)==K(-u) and K(u)>=0
        if abs(u)<=1:assert window(u)==1;C['exact_five_simplex_band_points']+=1
        else:assert window(u)!=1;C['out_of_band_nonplateau_controls']+=1
# Evaluate the H^2 minimum energy by exact polynomial integration after scaling a=1.
# k(v)=(1+v)e^-v; helper gives 1/4 of ∫_{0}^∞(h''q''+2h'q'+hq).
def derivative(p):return [((j+1)*p[j+1] if j+1<len(p) else F(0))-p[j] for j in range(len(p))]
def half(p,q):
    r=s=F(0); pp=p; qq=q
    for mult in [1,2,1]:
        s+=mult*sum(a*b*F(math.factorial(i+j),2**(i+j+1)) for i,a in enumerate(pp) for j,b in enumerate(qq))
        pp,qq=derivative(pp),derivative(qq)
    return s/4
base=[F(1),F(1)]
assert half(base,base)==F(1,2)
for i in range(2,34):
    p=[0]*i+[1,F(-i,11),F(i+1,19)]
    assert half(base,p)==0 and half(p,p)>0
    C['exact_clamped_halfline_variational_directions']+=1
# Nonuniform finite dictionaries, incl shifted interval with no zero and endpoint-zero cases.
for a in [mp.mpf('.22'),mp.mpf('1.4'),mp.mpf('3.1')]:
  k=lambda v:(1+a*abs(v))*mp.exp(-a*abs(v))
  for j in range(3):
    left=mp.mpf(['0','-0.8','1.25'][j]);W=mp.mpf('1.61')
    prev=0
    for n in [2,3,5,9,17,33]:
      u=sorted(set([left+W*(mp.mpf(v)/(n-1))**2 for v in range(n)]+([mp.mpf(0)] if left<=0<=left+W else [])))
      G=mp.matrix([[k(v-w) for w in u] for v in u]);one=mp.matrix([1]*len(u));mu=mp.matrix([k(v) for v in u])
      den=mp.re((one.T*mp.lu_solve(G,one))[0]);assert den>=prev-mp.mpf('1e-49') and den<1+a*W/4
      if j<2:
          d=one-mu;D=mp.re((d.T*mp.lu_solve(G,d))[0]);assert abs(den-1-D)<mp.mpf('1e-54')
          C['nonuniform_endpoint_or_interior_centered_gram']+=1
      prev=den;C['nonuniform_full_gram']+=1
    assert (1+a*W/4-den)/(a*W/4)<mp.mpf('.09')
def sumdict(map1,key,v):map1[key]=map1.get(key,0)+v
def times(A,B):
    out={}
    for i,a in A.items():
        for j,b in B.items():sumdict(out,i+j,a*b)
    return {i:a for i,a in out.items() if a}
def poly_us(d):
    # Fraction orthogonal Householder times cyclic shift -> every step is exactly noncommuting.
    v=[(j%3+1)*(-1)**j for j in range(d)];D=sum(x*x for x in v)
    return [[F(int(i==(j+1)%d))-F(2*v[i]*v[(j+1)%d],D) for j in range(d)] for i in range(d)]
def get(n):
    U=poly_us(n);E=[2*(j%3)-2+(j//3) for j in range(n)]
    assert any(U[i][j]*(E[i]-E[j]) for i in range(n) for j in range(n))
    assert all(sum(U[i][j]*U[k][j] for j in range(n))==int(i==k) for i in range(n) for k in range(n))
    qs={};V={}
    for m in range(1,(7*n)//4+1):
      if m<5*n/4:continue
      # Two independent descriptions: linear state recurrence of the integer-frequency polynomial vs matrix power numeric.
      tr=defaultdict(F)
      for start in range(n):
        S={(start,0):F(1)}
        for _ in range(m):
          A=defaultdict(F)
          for (j,s),c in S.items():
            for i in range(n):A[i,s+E[i]]+=U[i][j]*c
          S=A
        for (i,s),c in S.items():
          if i==start:tr[s]+=c/n
      w=16*max(0,1-4*abs(F(m,n)-F(3,2)))**2
      qs[m]=(dict(tr),w)
      for j,x in tr.items():
        for k,y in tr.items():sumdict(V,j-k,w*x*y)
      for h in [mp.mpf('.19'),mp.mpf('2.34'),mp.mpf('-1.7')]:
        M=mp.matrix([[mp.exp(1j*h*E[i]/n)*qmp(U[i][j]) for j in range(n)] for i in range(n)])
        lhs=sum(MM[i,i] for i in range(n))/n if (MM:=M**m) is not None else 0
        rhs=sum(qmp(c)*mp.exp(1j*h*j/n) for j,c in tr.items())
        assert abs(lhs-rhs)<mp.mpf('1e-64');C['noncommuting_frequency_and_power_trace_checks']+=1
    return V,qs,max(E)-min(E)
for n in [3,5,7]:
  V,qs,ran=get(n); VV=times(V,V)
  B=F(7,4)*ran
  ans=sum(V.values())
  means=[sum(v*K(F(j,n)/(a*B)) for j,v in V.items()) for a in [1,2,4]]
  assert ans==(means[0]-12*means[1]+32*means[2])/21;C['exact_all_charge_full_band_relative_pin']+=1
  for a in [mp.mpf('.07'),mp.mpf('.8'),mp.mpf('2.01')]:
    k=lambda j:(1+a*abs(j)/n)*mp.exp(-a*abs(j)/n)
    mean=sum(qmp(v)*k(j) for j,v in V.items()); m2=sum(qmp(v)*k(j) for j,v in VV.items())
    var=m2-mean**2;assert var>mp.mpf('1e-10')
    assert abs(qmp(ans)-mean)**2< a*mp.mpf(7)*ran/8*var
    assert qmp(ans)<(1+a*7*ran/16)*mean
    C['true_common_parameter_four_word_vs_product_mean_controls']+=1
# Direct orientation and conditioning checks of heavy tails, on genuinely decreasing a ranges.
for a in [mp.mpf('.001'),mp.mpf('.3'),mp.mpf('2.0')]:
  for H in [1,3,11,45,250]:
    tail=1-2/mp.pi*(mp.atan(H/a)+H*a/(a*a+H*H))
    assert 0<tail<4*a**3/(3*mp.pi*H**3)
    C['mean_sd_uniform_shrinking_window_tail']+=1
print(json.dumps(dict(C),sort_keys=True,indent=2))
