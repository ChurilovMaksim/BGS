"""Independent finite controls; no numerical test substitutes for asymptotic proofs."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import factorial, comb
import cmath

# 648 fourth Gaussian moment and exact rational sign.
V=F(1650797,4000000); K=F(-13640224739177,64000000000000)
Dlo=F("0.76282651181261497131"); Dhi=F("0.76282651181261497132")
assert K-Dhi<K-Dlo<0
assert F("-.358132")<(K-Dhi)/(16*V*V)<(K-Dlo)/(16*V*V)<F("-.358131")
moment=F(1)
for j in range(1,3): moment*=F(2*j-1)/(2*V)
assert moment==3/(4*V*V)
print("648: exact quartic correction interval, fourth/zeroth Gaussian moment")

# 649: transcript rectangles preserve separate independent bits and conditioning.
checks=0
for n in range(1,5):
    xs=list(product(range(2),repeat=n))
    for a,b in product(range(n),repeat=2):
        for u,v in product(range(2),repeat=2):
            R=[(x,y) for x,y in product(xs,repeat=2) if x[a]==u and y[b]==v]
            assert len(R)==2**(2*n-2)
            assert set(R)==set(product({x for x,y in R},{y for x,y in R}))
            checks+=1
print("649: rectangle controls",checks)

# 650/653: exact minimal excess profiles, residue parity and factorial counts.
def profiles(h):
    return [(a,b,c) for a in range(h+1) for b in range(h+1) for c in range(h+1)
            if a+2*b+3*c==h]
checks=0
for r in range(4):
  h=(-r)%4
  for a,b,c in profiles(h):
    J=3*a+4*b+5*c
    e=((r-J)//2)%2
    assert (r-J)%2==0
    for p in range(16):
      k=2*p+J; d=p+a+b+c
      assert k-2*d==h
      assert (k%4==r)==(p%2==e)
      den=2**p*factorial(p)*3**a*factorial(a)*4**b*factorial(b)*5**c*factorial(c)
      assert factorial(k)%den==0
      checks+=1
for a in range(40):
 for t in range(40):
    assert max(F(a),F(t,2))>=F(a,10)+F(45,100)*t
    assert F(a+t,4)<=F(3,4)*max(F(a),F(t,2))
print("650/653: exact residue/cycle symmetry",checks,"and 1600 factorial margin pairs")

# 651: translated weighted Gram identity exact rational weights on a cyclic grid.
checks=0
for n in range(2,18):
  w=[F(i+1,n*(n+1)//2) for i in range(n)]; f=[(-1)**i*F(i+2,3) for i in range(n)]
  for d in range(n):
    lhs=sum(w[x]*f[x]*f[(x+d)%n] for x in range(n))
    rhs=sum(w[(y-d)%n]*f[(y-d)%n]*f[y] for y in range(n))
    assert lhs==rhs
    checks+=1
print("651: weighted translated bilinear identities",checks)

# 652: rational 2d symplectic infinitesimal contraction for complementary copies.
# P projection and J standard symplectic matrix: PJ+JP^T=J for rank-one trace-1.
checks=0
for a,b,c in product(range(-4,5),repeat=3):
    d=1-a
    if a*d-b*c: continue
    P=((a,b),(c,d)); J=((0,1),(-1,0))
    mul=lambda A,B:tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    A=mul(P,J); B=mul(J,tuple(zip(*P)))
    assert tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))==J
    checks+=1
assert (1+1j)**2+(1-1j)**2==0
print("652: complementary phase and projection identities",checks)

# 654 star-cycle count via direct bounded positive compositions, equality of
# small finite counts with stars/bars after half-turn exclusion.
checks=0
for k in (3,5,7):
 for R in range(k, min(19,k+8),2):
    cap=(R-1)//2
    def cnt(k,L):
      if not k:return int(L==0)
      return sum(cnt(k-1,L-j) for j in range(1,min(cap,L)+1))
    # At most one component >cap, since R odd.
    expected=comb(R-1,k-1)-k*(comb(R-cap-1,k-1) if R-cap-1>=k-1 else 0)
    assert cnt(k,R)==expected
    checks+=1
print("654: star-cycle half-turn composition checks",checks)
