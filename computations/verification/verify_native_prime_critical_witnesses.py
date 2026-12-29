if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import gcd,isqrt,log,pi
import numpy as np
import json

def pairpower(k,p):
 x,y,a,b=1,0,3,2
 while k:
  if k%2:x,y=(x*a+2*y*b)%p,(x*b+y*a)%p
  a,b=(a*a+2*b*b)%p,(2*a*b)%p;k//=2
 return x,y
def certificate(n,f,L,a):
 assert (n-1)%L==0 and L*L>n and L%f==0
 assert pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//f,n)-1,n)==1
def primes():
 q=45833214*3**90+1;lo=2*q-1;certificate(q,3,3**90,2);certificate(lo,3,3**90,2)
 assert lo==800061244000735388772679122871834904391541001774173
 assert lo%8==5 and pairpower(q,lo)==(lo-1,0) and pairpower(2,lo)!=(1,0)
 q=3693626*5**63+1;hi=2*q+1;certificate(q,5,5**63,5);certificate(hi,q,q,2)
 assert hi==800927466709788760113042371813207864761352539062503
 assert hi%8==7 and pairpower(q,hi)==(1,0) and pairpower(1,hi)!=(1,0)
 return str(lo),str(hi)
def constants():
 a=F(3163,10**7);A=F(121,100)*a;Z=216*a*a;B=A*A+26*A*Z+F(11,2)*Z*Z;U=F(365,10**9);assert B<U and F(605,10**6)**2>U
 assert F(6,5)**2*F(1001,1000)<F(121,100)**2 and (152*F(1001,1000))**2*2<216**2
 assert 88*4*(7*F(22,7)/2)**2+88*(F(1415,1000)+4)**2<45400
 assert F(2,9)*F(1001,1000)+F(4,9)*118<53
 assert log(10**51/2)<118
 assert F(93,100)**2 < 45400*53*U < F(94,100)**2
 assert (F(9,100)+F(94,100))**2<F(11,10)
 for p in (1000,10**7,10**51):
  for d in range(2,1001):
   if d%2==0:
    k=3*d//2;ww=16*(1-F(6,p))**2;U1=ww*(1-k*k*U/2)**2
    if d==2 and p>=10**7:assert U1>F(1599,100)
   else:
    k=(3*d+1)//2;ww=32*(1-F(2,d)-F(7,p))**2;U1=ww*(1-k*k*U/2)**2
   assert 1-k*k*U/2>0 and U1>F(34,10)
 return float(B),2997
def analytic_grid():
 rng=np.random.default_rng(411703);tests=cost=large=0;worst=0;loads=0
 for n in (7,13,31,43,101,223):
  h=n+1;ms=np.arange((5*n+3)//4,7*n//4+1);w=16*np.maximum(0,1-4*np.abs(ms/n-1.5))**2
  g=np.arange(n)/h;y=np.exp(2j*np.pi*ms[:,None]*g)
  ww=np.sqrt(w)[:,None]
  for q in range(25):
   r=rng.uniform(-1,1,n)*rng.choice([0,.05,.4,.8,1,1.3,3,7,17],n)
   if q%3==0:
    idx=rng.choice(n,size=max(1,n//5),replace=False);r[idx]=n*(g[0]-g[idx])
   D=(r+n/2)%n-n/2;delta=D/n;L=np.abs(D)>1;S=~L;z=(g+delta)%1; H=np.mean(np.minimum(abs(D)**2,abs(D)))
   f=np.exp(2j*np.pi*ms[:,None]*z);obs=np.sum(w*abs(np.mean(f-y,axis=1))**2)
   assert obs<=45400*H+1e-12;worst=max(worst,obs/max(H,1e-20));tests+=1
   b=np.bincount(np.minimum(n-1,np.floor(z[L]*n).astype(int)),minlength=n);dv=np.bincount(np.minimum(n-1,np.floor(z[L]*n).astype(int)),weights=abs(D[L]),minlength=n)
   assert np.all(b*b<=16*dv+1e-11);loads+=int(np.sum(b>0))
   z2=(g+rng.random()*delta)%1;weights=rng.normal(size=n)+1j*rng.normal(size=n)
   bb=np.bincount(np.minimum(n-1,np.floor(z2*n).astype(int)),weights=abs(weights),minlength=n)
   v=np.sum(w*abs(np.mean(np.exp(2j*pi*ms[:,None]*z2)@np.diag(weights),axis=1))**2)
   assert v<=88*np.mean(bb**2)+1e-10;large+=1
   # Direct discrete Fejer phase identity with SAME assigned label probabilities.
   xx=np.abs(rng.uniform(-.5,.5,n));jj=np.arange(1,h)
   sq=4*np.mean(np.sin(pi*jj[:,None]*xx)**2,axis=1)
   for J in range(2,h+1,2):
    rhs=np.sum((J-jj[:J-1])*sq[:J-1])/J**2
    assert np.mean(np.minimum(1,J*xx)**2)<=4*rhs/3+1e-13;cost+=1
 return tests,loads,large,cost,worst
def main():
 lo,hi=primes();B,tests=constants();c,n,k,f,r=analytic_grid()
 return dict(physical_maximal_inert_prime=lo,physical_split_index_two_prime=hi,independently_checkable_primality_certificates=4,largest_native_chronological_budget_rational_upper=float(B),exact_odd_even_branch_threshold_checks=tests,quadratic_short_linear_long_transport_cases=c,arrived_cost_bin_bucket_checks=n,complex_weight_positive_band_sieve_tests=k,one_common_cost_pair_fejer_checks=f,largest_empirical_amplitude_square_to_cost=r,scope='Finite actual fixed 10^-80 physical bounds via exact certified orders and rigorously estimated power traces; no infinite fixed coupling limit.')
if __name__=='__main__':print(json.dumps(main(),indent=2,sort_keys=True))
