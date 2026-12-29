"""Finite exact calendar kernels and arbitrary/near-extremal spectral controls; no native asymptotic inference."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
import cmath, itertools, json, math, random
rng=random.Random(6321054)
def trace(z,m):return sum(cmath.exp(2j*math.pi*(m*x%1)) for x in z)/len(z)
def terms(n,k):
 return [(Q(r,n),min(Q(r,n),1-Q(r,n)),16*max(Q(0),1-4*abs(Q(r,n)-Q(1,2)))**2) for r in range(1,n)]
def calc(z,K):
 n=len(z);p=[abs(trace(z,m))**2 for m in range((K+1)*n)]; d=2*sum((1-m/n)*p[m] for m in range(1,n));v=[]
 for k in range(K+1):
  A=terms(n,k)
  tri=sum(float(s)*p[k*n+i] for i,(_,s,_) in enumerate(A,1)); vv=sum(float(w)*p[k*n+i] for i,(_,_,w) in enumerate(A,1))
  assert tri<=0.5*(2*k+1)**2*d+1e-10
  assert vv<=16*(2*k+1)**2*d+1e-10
  v.append(vv)
 return d,v
kernel=tel=cases=brute=sharp=deg=0
for n in range(2,54):
 l=n//2
 for r,(_,s,w) in enumerate(terms(n,0),1):
  assert sum(1 for j in range(l) if l<=r+j<n)==min(r,n-r)
  assert w<=32*s
  if n%2==0 and 2*r==n:assert w==32*s
  kernel+=1
 for b in (0,l,n-l,n,2*n+3):
  for a in range(-n,n+2,5):
   for j in range(a-1,a+n+b+2):
    B=lambda c,d: int(c<=j<c+d)
    assert B(a+n,b)-B(a,b)==B(a+b,n)-B(a,n)
    tel+=1
for n in (3,6,7,9,12,17,31,41):
 arrays=[[rng.random() for j in range(n)] for i in range(9)]
 arrays += [[0.0]*n,[j/n for j in range(n)],[int(j%3==0)*1e-5 for j in range(n)],[(j%4)/4 for j in range(n)]]
 for z in arrays:calc(z,3); cases+=4
for n in range(2,7):
 for z in itertools.combinations_with_replacement(range(6),n):
  calc([j/6 for j in z],2);brute+=3
for n in (32,64,96):
 a=.0007;z=[(j+a*((-1)**j)/(2*math.pi))/n for j in range(n)]; d,v=calc(z,4)
 for k in range(5):
  # Exact alternating/even fold form factor.
  assert abs(v[k]-16*math.sin((k+.5)*a)**2)<1e-13
  assert abs(d-math.sin(a/2)**2)<1e-13
  assert abs(v[k]/d/(16*(2*k+1)**2)-1)<1e-5
  sharp+=1
for n in (41,101,181,251):
 a=.001;p=(n-1)//2;z=[(j+a*math.cos(2*math.pi*p*j/n)/(2*math.pi))/n for j in range(n)]
 d,v=calc(z,3);u=p/n
 assert abs(d/a**2-u*(1-u)/2)<3e-5
 for k in range(4):
  c=sum(16*(1-4*abs(x-.5))**2*(k+x)**2 for x in (u,1-u))/4
  assert abs(v[k]/a**2-c)<.003
  deg+=1
print(json.dumps(dict(status='PASS',calendar_multiplicity_and_tent=kernel,exact_telescope_atoms=tel,all_spectra_bands=cases,exhaustive_multiset_bands=brute,even_sharp_ratios=sharp,odd_sharp_derivative_controls=deg),sort_keys=True))
