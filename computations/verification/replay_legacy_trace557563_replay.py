if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from math import factorial
from itertools import product
# Different character labels: exact real+imag at roots i via small integer sample.
chars=0
for n in product(range(-4,5),repeat=4):
 vals=(sum(n),n[0]-n[2],n[1]-n[3],n[0]-n[1]+n[2]-n[3])
 if not any(vals):assert n==(0,0,0,0)
 if vals[:3]==(0,0,0):assert n==(n[0],-n[0],n[0],-n[0])
 chars+=1
# HJ top single-mode coefficient after factor c^n.
r={1:Q(1)};v={1:-Q(29,4)}
r[2]=v[1]/2;v[2]=-Q(29,2)*r[2]
r[3]=(v[2]+v[1]**2/2)/3;v[3]=-Q(87,4)*r[3]
r[4]=(v[3]+v[1]*v[2]+v[1]**3/6)/4
assert r[2]==-Q(29,8) and r[4]==-Q(24389,96)
# Bare alternative witness l=-1 p=8 opposite sign second coefficient.
assert Q(8,2)+Q(3,8)==Q(35,8)
# Exact primitive phase intensity moments and unmatched alternating count.
counts=[]
for k in range(1,5):
 A=[x for x in product(range(k+1),repeat=4) if sum(x)==k]
 m=lambda a:factorial(k)//__import__('math').prod(factorial(j) for j in a)
 bare=Q(sum(m(a)**2 for a in A),4**k)
 extra=Q(0)
 for a,b in product(A,repeat=2):
  d=tuple(x-y for x,y in zip(a,b))
  if d!=(0,0,0,0) and d==(d[0],-d[0],d[0],-d[0]) and d[0]%2==0:
   extra+=Q(m(a)*m(b),4**k)*(-1 if (d[0]//2)%2 else 1)
 counts.append((bare,extra))
assert counts[1]==(Q(7,4),0) and counts[3]==(Q(679,64),-Q(9,32))
# Fourier norm sums oblique coefficients from ordinary half translation.
rcoef={0:Q(1),1:Q(1,2),-1:Q(1,2),7:-Q(1,2),-7:-Q(1,2),6:-Q(1,4),-6:-Q(1,4),8:-Q(1,4),-8:-Q(1,4)}
w={(p,l):c*c/200**2 for p,c in rcoef.items() for l in (-1,1)}
assert sum(p*p*c for (p,l),c in w.items())==Q(3,1600)
assert sum(l*l*c for (p,l),c in w.items())==Q(9,80000)
assert sum(p*l*c for (p,l),c in w.items())==0
assert sum((p-Q(3*l,4))**2*c for (p,l),c in w.items())==Q(2481,1280000)
print(dict(character_tests=chars,top_HJ=[str(r[2]),str(r[4])],intensity_moments=[tuple(map(str,x)) for x in counts],quartic_coeff='2481/1280000'))
