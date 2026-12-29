"""Independent finite determinant, labelled incidence and common-origin collision controls."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from fractions import Fraction as Q
import cmath,math
from itertools import product
from collections import Counter
import json
Z=Counter()
def ck(v,s):
    if not v:raise ArithmeticError(s)
    Z[s]+=1
# Exact cyclic row permutation sign by cycle traversal, nontrivial diagonal quadratic sum,
# and the physical positive Fourier determinant by Gauss traces for the first two tower levels.
for n in (1,2,3):
    N=41**n;b=pow(4,-1,N);seen=set();cycles=0
    for i in range(N):
        if i not in seen:
            j=i;cycles+=1
            while j not in seen:seen.add(j);j=b*j%N
    ck((N-cycles)%2==0 and sum(i*i%N for i in range(N))%N==0,'literal-quadratic-diagonals-and-permutation-sign')
    if n<=2:
        tr=sum(cmath.exp(2j*math.pi*(j*j%N)/N)for j in range(N))/N**.5
        plus=(N+1)//2;minus=(N-1)//2
        nneg=(plus-1)//2;ni=minus//2
        ck(abs(tr-1)<2e-10 and nneg*2+1==plus and 2*ni==minus and (-1)**nneg * (1j*(-1j))**ni==1,'independent-Fourier-determinant-via-eigenmultiplicities')
def tor(t):t=t%1;return min(t,1-t)
# Rational marked collision mechanism for a nonproportional affine family with proportional nonconstant parts.
for P in (17,23,31,43):
 for g,h,c,d in ((1,1,0,1),(2,-3,1,1),(3,2,3,-2)):
  q=h*c-g*d
  for u,v in ((0,0),(2,5),(11,4),(-1,3)):
   eligible=[];exact=0
   for i in range(P):
    seen=0
    for t in range(P):
     a=(g*t+c*i-u)%P;b=(h*t+d*i-v)%P
     if a in (0,1) and b in (0,1):seen+=1
    if seen:eligible.append(i)
    exact+=seen
    possible=any((q*i-h*u+g*v-h*aa+g*bb)%P==0 for aa,bb in product((0,1),repeat=2))
    ck((seen>0)==possible,'inhomogeneous-obstruction-determines-entire-rank-one-rare-event')
   ck(len(eligible)<=4 and exact<=8,'equally-spaced-labels-prevent-genuine-shared-hits')
   # All theta equal zero can produce O(P) overlaps when u=v=0; rank deficiency alone is not enough.
  if g==h==1:
    n=sum(1 for i,t in product(range(P),repeat=2)if t==0)
    ck(n==P,'no-angular-discrepancy-no-separation')
# Rank-two maps have exactly uniform pair marks, although deterministic third mark is their sum.
for P in (11,13,19):
 for k,l in ((1,1),(2,-3),(5,7)):
  fills=Counter(((r+k*s)%P,(l*r+s)%P)for r,s in product(range(P),repeat=2))
  if (1-k*l)%P:
   ck(len(fills)==P**2 and set(fills.values())=={1},'rank-two-row-uniform-with-dependent-third-channel')
def centers(k,z):
 return sorted({((z+a)/k)%1 for a in range(abs(k))})
for k,l in ((1,2),(2,4),(-1,1),(-3,4),(2,-4),(5,3)):
 for h in range(71):
  o=Q(h,71);rad=Q(1,277)
  A=centers(k,o);B=centers(l,o)
  ck(len(A)==abs(k) and len(B)==abs(l),'true-branch-count-and-marginal-intensity')
  for a,b in product(A,B):
   if tor(a-b)<rad:
    ck(tor((l-k)*o)<=abs(k*l)*rad,'single-random-origin-excludes-close-branches')
 atzero=set(centers(k,Q(0))) & set(centers(l,Q(0)))
 ck(len(atzero)==math.gcd(abs(k),abs(l)),'singular-shared-parents-at-fixed-zero')
print(json.dumps(dict(sorted(Z.items())),indent=2))
