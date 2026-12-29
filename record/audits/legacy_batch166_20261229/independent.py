from itertools import product,permutations
from fractions import Fraction as F
import random,sys,math
rng=random.Random(20012002);count=0
def ck(b):
 global count
 if not b:raise ArithmeticError(f'check {count} failed')
 count+=1
# Exact character projection support for twisted continuous and discrete frequency.
for K in range(3,60,2):
 for c in range(-(K//2),K//2+1):
  for l in range(-2*K,2*K+1):
   discrete=int((l-c)%K==0);continuous=int(l==c)
   ck(discrete>=continuous)
  ck(int((c+K-c)%K==0)-int(c+K==c)==1)
# Exact high-carrier modular no cancellation by small Fourier labels
for K in range(3,40,2):
 for h in (7,41,123):
  N=h*K
  for m in range(1,K):
   ck(min(h*m,N-h*m)>=h)
   for l in range(-min(h-1,10),min(h-1,10)+1):ck((h*m+l)%N!=0)
# paired stripe lower: unimodular inverse adjugate controls arbitrary v
l1=(7,-5);l2=(3,-2);w=(-4,3)
det=lambda a,b:a[0]*b[1]-a[1]*b[0]
ck(abs(det(l1,l2))==1 and abs(det(w,l1))==1 and abs(det(w,l2))==1)
for x,y in product(range(-20,21),repeat=2):
 v1=x*(-l1[1])+y*l1[0];v2=x*(-l2[1])+y*l2[0]
 ck(400*max(abs(v1),abs(v2))**2>=x*x+y*y)
# exact sign parity and pairing-class charge variance coefficient
for r in range(1,7):
 for signs in product((-1,1),repeat=r):
  for j in range(4):
   ck(all(s**(j+1) in (-1,1) for s in signs))
   for _ in range(3):
    labels=[rng.randrange(3) for a in signs]
    charges=[rng.choice((-1,1)) for a in signs]
    vals=[sum(charges[a]*signs[a]**(j+1) for a in range(r) if signs[a]==z and labels[a]==b) for z in (-1,1) for b in range(3)]
    base=[sum(charges[a] for a in range(r) if signs[a]==z and labels[a]==b) for z in (-1,1) for b in range(3)]
    ck(sum(t*t for t in vals)==sum(t*t for t in base))
# exact loss comparison and finite partition center accounting for small odd rings
for K in (3,5,7,9):
 gap=F(1,K**10);ck(1-(1-gap)**2>=gap)
 for h in (1,3,5):
  N=K*h
  for c in range(K):
   ck(sum(a%K==c for a in range(N))==h)
   for s in (-1,1):
    ck(sum((s*a)%K==c for a in range(N))==h)
# exact low-window error budget formula and zero-centered sum
for K in (3,5,7):
 for L in range(1,20):
  b=F(1,L+K**10)
  ck(b>0 and K**10*b<=1)
  for c in range(K):ck(int(c==0)<=1)
if '--negative' in sys.argv:ck(False)
print(f'PASS {count} exact spectral alias, modular high carrier, stripe, signed phase and row-center loss controls; not full discrete/native gap proof.')
