"""Independent exact arithmetic and finite check TRACE234–240."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent verifier as a script.')
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, prod, ceil
# π<355/113, cosine alternating-series lower bound to sixth order.
A0=F(18001,100000)
xx=F(355,113)*A0
assert 1-xx**2/2+xx**4/24-xx**6/720>F('0.84431')
# A<0.18002, use π>3.14159 and 4th-order cosine upper (not tight enough? use 8th).
A1=F('0.18002');xx=F('3.14159')*A1
assert 1-xx**2/2+xx**4/24-xx**6/720+xx**8/40320 < F('0.84431')
# Independent exact integer all cyclic unit-class gaps 447..6000.
exc={504,560,616,840}
found=set(); maxgap=F(0); worst=None; egs={}
for b in range(447,6001):
 g=gcd(56,b);a=[[] for _ in range(g)]
 for v in range(b):
  if gcd(v,b)==1:a[v%g].append(v)
 for r,L in enumerate(a):
  if gcd(r,g)>1:assert not L;continue
  assert L
  gap=max([L[0]+b-L[-1]]+[v-u for u,v in zip(L,L[1:])])
  if F(gap,b)>=A0:
   assert F(gap,b)>A1
   found.add(b); egs[b]=max(egs.get(b,F(0)), F(gap,b))
  else:
   assert F(gap,b)<=F(1,6),(b,r,gap)
   if F(gap,b)>maxgap:maxgap=F(gap,b);worst=(b,r,gap)
assert found==exc and maxgap==F(1,6)
print('447..6000 exact cyclic gaps PASS',egs,worst)
# Sieve survivor bound, all 64 subsets.
assert F(2,22)<A0-F(1,23)
surv=[];bound=F(0)
for k in range(7):
 for P in combinations([3,5,11,13,17,19],k):
  R=prod(P);factor=prod(F(2*l,l-1) for l in P)
  if factor+1>=A0*R:
   surv.append(P)
   bound=max(bound,56*(factor+1)/A0)
assert surv==[(),(3,),(5,),(11,),(13,),(17,),(3,5),(3,11),(3,13)]
assert bound<2645
print('sieve exact bound',bound,float(bound))
# Exact widened phase interval exclusions.
lo=F('0.88797590');hi=F('0.88797628')
def frac_candidate(b):
 a=ceil(lo*b)
 return a if F(a,b)<=hi else None
assert all(frac_candidate(b) is None for b in range(1,1339))
assert frac_candidate(1339)==1189
bs=sorted({b for bp in exc for b in ([bp] if bp%3 else [])+[3*bp]})
assert bs==[560,616,1512,1680,1848,2520]
assert all(frac_candidate(b) is None for b in bs)
print('small denominator and exception exclusion PASS')
# TRACE237: direct exact Fourier character sum for delta-masses and omitted label in split/nonsplit fields.
# In √2 basis Tr(beta*x)=2(b0*x0+2*b1*x1); N(beta)=b0²−2b1².
# W is sum over t ∈ F_q*\{t_b} e(N(beta)/t)/q².
# q² LHS coefficient polynomial; RHS q²(D_iso−E_b/q) = q²1_Nx=0 − (2q−2) − q e(−N(x)t_b/q).
# Reduce mod cyclotomic by subtract common coefficient of e^k.
for q in [7,11,13,17,23]:
 inv=[0]+[pow(t,-1,q) for t in range(1,q)]
 B=[(a,b,(a*a-2*b*b)%q) for a,b in product(range(q),repeat=2) if a or b]
 split=pow(2,(q-1)//2,q)==1
 for x0,x1 in product(range(q),repeat=2):
  nx=(x0*x0-2*x1*x1)%q
  # sum each t, then all except t_b.
  by=[]
  total=[0]*q
  for t in range(1,q):
   c=[0]*q
   for a,b,n in B:c[(2*a*x0+4*b*x1+n*inv[t])%q]+=1
   by.append(c)
   for i in range(q):total[i]+=c[i]
  for t,c in enumerate(by,1):
   rhs=[0]*q;rhs[0]=q*q*(nx==0)-(2*q-2);rhs[-nx*t%q]-=q
   dif=[u-v-r for u,v,r in zip(total,c,rhs)]
   ok=len(set(dif))==1
   assert ok==split,(q,x0,x1,t)
 print('cone delta masses q',q,'split',split,'cases',q*q*(q-1))
# TRACE238 Z-bound scalar inputs inherited from prior certificates.
mu=F('1.9154753');mu_lo=F('1.9154712');lam_lo=F('5.8284');r16=F('1.6677')
C8=(1+lam_lo**-495)*(F(1,2)+F('1506.18')*mu_lo**-495)
C16=F(227300)*(r16/mu)**495
assert C16<F('3.8e-25')
assert C8-F(1,2)<F('1e-135')
assert 2*C8*C8+2*C16*C16<F('0.5000001')
# Rankin asymptotic constant robust log bounds via positive atanh series log x.
def log_interval(x,n=100):
 assert x>0
 u=(x-1)/(x+1)
 if u<0:
  a,b=log_interval(1/x,n);return -b,-a
 val=2*sum(u**(2*j+1)/F(2*j+1) for j in range(n))
 err=2*u**(2*n+1)/((2*n+1)*(1-u*u))
 return val,val+err
# e^-1 upper < 0.367879442 from factorial partial sum lower of e.
e_lo=sum(F(1,prod(range(1,k+1))) for k in range(15))
assert 1/e_lo<F('0.367879442')
xi_lo=F('2.4586893')
Lambda_lo,Lambda_hi=log_interval(mu**2/xi_lo)
assert F('0.40029')<Lambda_lo<Lambda_hi<F('0.40031')
_,loglam_hi=log_interval(F('5.828428'))
assert (F('5.828428')-3)**2>8
_,eloss_hi=log_interval(1/(1-F('0.367879442')))
const_hi=1+loglam_hi*eloss_hi/(2*Lambda_lo)
assert const_hi<F('2.010')
print('K2 Z scalar bound and asymptotic factor',float(const_hi),'PASS')
# representative geometric base floor.
# sqrt λ =1+sqrt2 <2.414214.
assert (F('2.414214')-1)**2>2
assert xi_lo/F('2.414214')>F('1.018422')
# sharper upper sqrt λ for exact 1.0184224
assert (F('2.414213563')-1)**2>2
assert xi_lo/F('2.414213563')>F('1.0184224')
print('J3/K2 conditional exponent PASS')
# Margin repair using inherited raw cross-positive lower certificate at j9,
# where table K_j=0.009975 is smaller than rounded K_min=0.0099848.
Ktab=F('0.009975');Kmin_hi=F('0.0099848');Kplus_lo=F('0.0099847')
assert Kmin_hi>Ktab
assert F('.99')*Ktab-F('.01')*Kmin_hi<F('.98')*Ktab
assert Kplus_lo-F('.01')*Kmin_hi>=F('.99')*Ktab
assert Kplus_lo-F('.02')*Kmin_hi>=F('.98')*Ktab
print('j9 pre-margin numerator inequalities PASS')
