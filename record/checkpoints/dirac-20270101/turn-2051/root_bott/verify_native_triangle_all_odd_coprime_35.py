if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
import hashlib,json,numpy as np,sympy as s
from sympy.polys.fields import field
from sympy.polys.domains import GF
K,u=field('u',GF(5));q=u**-2
r=lambda z:(z**7-1)**2*(z+1)**2/z**8
A={0:K.zero};a={0:K.one}
for j in range(1,4):
 a[j]=u**(-4*j-3*j*j)
 for l in range(1,j+1):a[j]/=4*r(u**(8*l))
 z=u**(4+8*(j-1));A[j]=A[j-1]+4*r(z)*(z-z**-1)
f3=(q-1)*(-A[1]*a[1]**4*q-A[1]*a[1]**2*a[2]*q+A[2]*a[1]**2*a[2]+A[2]*a[2]**2*(q**3+q**2+q+1))
f=f3-(q-1)*A[3]*a[1]*a[3]*(q**2+q+1)
assert f.numer.degree()==676 and f.denom.degree()==922
phi3=K.ring.gens[0]**2+K.ring.gens[0]+1
assert f3.numer.gcd(phi3).degree()==f3.denom.gcd(phi3).degree()==0
unit,fac=f.numer.factor_list();assert [(g.degree(),m) for g,m in fac]==[(1,176),(4,1),(4,1),(6,1),(176,1),(310,1)]
prod=K.ring.one*unit
for g,m in fac:prod*=g**m
assert prod==f.numer and fac[0][0]==K.ring.gens[0]
res=[]
for g,m in fac[1:]:
 d=g.degree();p=np.array([int(g.get((j,),0))%5 for j in range(d)],dtype=np.int64);assert p[0]!=0 and int(g.LC)==1
 def mul(a,b):
  # Coefficients in 0..4, convolution entries <=16d: exact int64.
  c=np.convolve(a,b)%5
  for j in range(2*d-2,d-1,-1):
   if c[j]:c[j-d:j]=(c[j-d:j]-c[j]*p)%5
  return c[:d]
 one=np.zeros(d,dtype=np.int64);one[0]=1;xx=np.zeros(d,dtype=np.int64);xx[1]=1
 def pw(n):
  out=one.copy();base=xx.copy()
  while n:
   if n&1:out=mul(out,base)
   n>>=1
   if n:base=mul(base,base)
  return out
 assert np.array_equal(pw(5**d),xx)
 degchecks=[]
 for prime in s.factorint(d):
  rem=(pw(5**(d//prime))-xx)%5
  R=K.ring.from_dict({(j,):int(b) for j,b in enumerate(rem) if b})
  G=g.gcd(R);assert G.degree()==0;degchecks.append(int(prime))
 M=5**d-1;odd=M;two=0
 while odd%2==0:odd//=2;two+=1
 oddpower=pw(odd);assert not np.array_equal(oddpower,one)
 res.append(dict(degree=d,distinct_prime_frobenius_checks=degchecks,two_adic_order_bound=two,odd_power_digest=hashlib.sha256(bytes(oddpower.astype(np.uint8))).hexdigest(),coefficients_ascending=p.astype(int).tolist()+[1]))
 print('factor',d,'irreducible and no odd-order root: PASS',flush=True)
out=dict(factor_degree_multiplicities=[(g.degree(),m) for g,m in fac],total_degree=f.numer.degree(),odd_root_exclusion_factors=len(res),N3_numerator_degree=f3.numer.degree(),N3_denominator_degree=f3.denom.degree(),N3_gcd_both_degree=0,certificate=res)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='certificate'},sort_keys=True))
