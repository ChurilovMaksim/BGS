"""Independent exact/deterministic controls for the finite-replica countermodel and full compression Fourier inverse."""
if not __debug__:raise RuntimeError('Assertions must be enabled.')
from itertools import product,combinations_with_replacement
from fractions import Fraction as F
from math import exp,pi,cosh,log,sqrt,prod
import numpy as np,mpmath as mp,json
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
from functools import lru_cache
# Exact de Bruijn frequencies by the Fredricksen recursion, plus genuinely enlarged words.
def db(n):
 a=[0]*(2*n+2);s=[]
 def rec(t,p):
  if t>n:
   if n%p==0:s.extend(a[1:p+1])
   return
  a[t]=a[t-p];rec(t+1,p)
  for y in range(a[t-p]+1,2):a[t]=y;rec(t+1,t)
 rec(1,1);return s
sub=0
for n in range(3,14):
 a=db(n);assert len(a)==2**n
 for pos in (0,1,len(a)//2,len(a)-1):
  b=a[:pos]+[0]+a[pos:]
  for k in range(1,min(6,n)+1):
   def tab(x):
    xx=x+x[:k];out={}
    for i in range(len(x)):
     m=tuple(xx[i:i+k]);out[m]=out.get(m,0)+1
    return out
   A,B=tab(a),tab(b);assert all(t==2**(n-k) for t in A.values()) and max(abs(B.get(w,0)-t) for w,t in A.items())<=k;sub+=len(A)
# Independent likelihood calculation: under +, Gx/(Gx+Gy)~Beta(2,1), final block tail is an elementary scalar CDF. Compare quadrature of the independent product with tilted Fourier law and exact p2=1/6.
x,w=leggauss(46);u=(x+1)/2;bw=w*u;r=u/(1-u);MAP=[];errs=[]
for k in range(1,6):
 ra=np.array([1.]);wt=np.array([1.])
 for _ in range(k-1):ra=(ra[:,None]*r).ravel();wt=(wt[:,None]*bw).ravel()
 eta=float(wt@(1/(1+ra))**2); tilt=(pi/4)**k/(2*pi)*quad(lambda s:((1+4*s*s)/cosh(pi*s))**k/(s*s+.25),0,100,epsabs=1e-14)[0];assert abs(eta-tilt)<7e-7;MAP.append(tilt);errs.append(abs(eta-tilt))
assert abs(MAP[0]-.25)<1e-13 and abs(MAP[1]-1/6)<1e-13
# Actual canonical antiphased block coefficients; stably take a geometric subsequence and enumerate all finite decoded signs under arbitrary nondegenerate posterior bits.
mp.mp.dps=75; f=lambda x:x/(1+x*x); atom=0;worst=0.
for vv in [mp.mpf('.12'),mp.pi,2*mp.pi-mp.mpf('.19')]:
 coef=[f(vv+6*mp.pi*4**j)-f(vv+6*mp.pi*4**j+2*mp.pi) for j in range(10)];assert all(4*abs(y)<abs(x) for x,y in zip(coef,coef[1:]));assert all(sum(abs(x) for x in coef[i+1:])<abs(coef[i])/3 for i in range(9))
 vals=[sum(b*c for b,c in zip(sign,coef)) for sign in product((-1,1),repeat=10)];assert len(set(vals))==len(vals);atom+=len(vals)
# General U(n) branching independently by direct Weyl alternants on nonunit circle rational specializations, Laurent polynomial identity then analytic. Empty and full diagram corner cases included.
@lru_cache(None)
def det(a):
 if len(a)==0:return F(1)
 return sum((-1)**j*a[0][j]*det(tuple(tuple(r[i] for i in range(len(a)) if i!=j) for r in a[1:])) for j in range(len(a)))
@lru_cache(None)
def char(p,z):
 n=len(p);D=det(tuple(tuple(t**(n-1-i) for i in range(n)) for t in z));return det(tuple(tuple(t**(p[i]+n-1-i) for i in range(n)) for t in z))/D
@lru_cache(None)
def dim(p):return prod(F(p[i]-p[j]+j-i,j-i) for i in range(len(p)) for j in range(i+1,len(p)))
count=0;visible=0;inv=0;balanced=0;z=tuple(map(F,(2,3,5,7,11)))
for n in (2,3,4,5):
 for lam in combinations_with_replacement(range(-3,4),n):
  lam=lam[::-1];terms=list(product(*(range(lam[i+1],lam[i]+1) for i in range(n-1))));sz=sum(lam)
  assert char(lam,z[:n])==sum(char(mu,z[:n-1])*z[n-1]**(sz-sum(mu)) for mu in terms)
  assert sum(map(dim,terms))==dim(lam);nz=sum(dim(mu) for mu in terms if sum(mu)==sz);assert (nz>0)==(lam[0]>=0>=lam[-1]);count+=1
  if nz:visible+=1
  else:inv+=1
  if sz==0:assert nz/dim(lam)>=1-F(2*sum(max(i,0) for i in lam),n);balanced+=1
# Full actual U(2) Haar cofactor integral: free residue variable is uniform; phase integration and Gauss integration produce exact finite character mode averages through independent numerical basis.
def chi2(t,d,p,q):
 h0=1.;h1=t
 if p==q:return d**q
 for j in range(2,p-q+1):h0,h1=h1,t*h1-d*h0
 return d**q*h1
xx,ww=leggauss(14);bb=np.exp(2j*pi*np.arange(23)/23);maxe=0.;ints=0;dark=0
for theta,phi in ((.1,.1),(.4,1.3),(-1.1,2.4),(.05,3.0)):
 Z,Z1=np.exp(1j*theta),np.exp(1j*phi)
 for p in range(-4,5):
  for q in range(-4,p+1):
   val=0j
   for t,v in zip((xx+1)/2,ww/2):
    c=t*Z+(1-t)*Z1 # Q=z-c ; Q*=1−conj(c) z ; P_b=z²−(c+b conj(c))z+b.
    val+=v*np.mean(chi2(c+bb*c.conjugate(),bb,p,q));
   a=(1/(p-q+1)) if p>=0>=q else 0;err=abs(val-a*chi2(Z+Z1,Z*Z1,p,q));maxe=max(err,maxe);assert err<7e-13;ints+=1;dark+=not a
print(json.dumps(dict(genuine_cyclic_bit_frequencies=sub,independent_beta_product_MAP_errors=MAP,max_Beta_quadrature_difference=max(errs),superincreasing_posterior_prefixes=atom,actual_signature_Weyl_branching_comparisons=count,visible_signatures=visible,invisible_signatures=inv,balanced_Weyl_bounds=balanced,actual_U2_open_reflector_character_integrals=ints,invisible_actual_port_controls=dark,max_Haar_cofactor_integral_residual=maxe),sort_keys=True,indent=2))
