#!/usr/bin/env python3
"""Exact native quadratic action, independent two-color word/DFT distributions and optimizer controls."""
from collections import Counter
from itertools import product
import random,math,cmath,json

def ck(v,s):
 if not v:raise ArithmeticError(s)
def sign(x,n):
 j=(2*x+n//2)%n-n//2;return 1 if 4*abs(j)<n else -1
def Q(a,b):return 3*a*a-2*a*b+3*b*b
def phase(n,z,x):return -pow(8,-1,n)*Q(z,x)%n
def check_hist(n,phases):
 actual=Counter();target=Counter();L=len(phases)
 for x,z in product(range(n),repeat=2):
  # arbitrary unitary masks are powers of the same primitive n-th root
  v=phase(n,z-4,x-4)-phase(n,z,x)+phases[(z-2)%n]-phases[(x-2)%n];actual[v%n]+=1
 for i,j in product(range(n),repeat=2):target[(-phases[i]+2*i+phases[j]+2*j)%n]+=1
 ck(actual==target,'independent exact group-ring raw quadratic trace vs Fourier-coefficient product')
def run():
 rng=random.Random(2773);tot=count=phase_pairs=0
 for n in list(range(3,40,2))+[49,63,81]:
  for _ in range(8):check_hist(n,[rng.randrange(n) for _ in range(n)]);count+=1;tot+=n*n
  for x in range(n):
   for z in range(n):
    ck(Q(z-4,x-4)-Q(z,x)==-16*(z+x)+64,'unreduced actual quadratic phase with centered shift');phase_pairs+=1
 for n in [101,1009,65537,1000000007,10**18+3]:
  for _ in range(1000):
   z,x=rng.randrange(n),rng.randrange(n);ck((phase(n,z-4,x-4)-phase(n,z,x)-2*(z+x-4))%n==0,'large odd modular phase');phase_pairs+=1
 enums=[]
 for n,order in [(3,4),(5,4),(7,3),(9,3),(11,2),(13,2)]:
  z=[cmath.exp(4j*math.pi*i/n) for i in range(n)];r=[cmath.exp(2j*math.pi*i/order) for i in range(order)];m=0
  for mask in product(r,repeat=n):
   a=sum(x*y for x,y in zip(mask,z))/n;b=sum(x*y.conjugate() for x,y in zip(mask,z))/n;m=max(m,abs(a*b))
  optimum=1/(n*math.sin(math.pi/(2*n)))**2;c=sum(sign(i,n)*z[i] for i in range(n))/n
  ck(abs(c.imag)<1e-12 and abs(c.real*c.real-optimum)<1e-14 and m<optimum+1e-13,'discrete positive real binary and restricted-alphabet maximum');enums.append(dict(N=n,alphabet=order,masks=order**n,finite_alphabet_max=round(m,12),all_phase_proved_max=round(optimum,12)))
  if order%2==0:ck(abs(m-optimum)<1e-13,'binary admitted exact extremal value')
 u=0;D=1;running=[]
 for h in range(1,151):
  D,u=3*D+8*u,D+3*u;ck(D*D-8*u*u==1,'Pell determinant');ck((D-1)%u==0 if h==1 else 2*u<D-1<3*u,'only first continuum lag');
  if h<6:running.append([h,u,D])
 return dict(exact_group_ring_mask_cases=count,raw_quadratic_words=tot,integer_phase_identities=phase_pairs,high_lag_cyclic_Pell_exclusions=149,first_Pell_cases=running,finite_alphabet_controls=enums)
if __name__=='__main__':print(json.dumps(run(),indent=2))
