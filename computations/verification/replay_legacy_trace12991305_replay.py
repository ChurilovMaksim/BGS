if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from math import comb
import sympy as s
# 1299 exact collision bookkeeping and marginal counts.
c=0
for m in range(3,11):
    # synthetic exact wrapped angular grid, distinct labels can share angle
    angles=[(j*j+2*j)%19 for j in range(m)]
    for bins in range(2,8):
        buckets={}
        for a,b in combinations(range(m),2):
            z=bins*((angles[a]+angles[b])%19)//19
            buckets.setdefault(z,[]).append((a,b))
        allcoll=sum(comb(len(g),2) for g in buckets.values())
        coll=[(a,b) for g in buckets.values() for a,b in combinations(g,2)]
        disjoint=[(a,b) for a,b in coll if not(set(a)&set(b))]
        overlap=[(a,b) for a,b in coll if set(a)&set(b)]
        assert allcoll==len(disjoint)+len(overlap)
        charges=[]
        for a,b in disjoint:
            q=tuple(int(i in a)-int(i in b) for i in range(m))
            charges.extend([q,tuple(-i for i in q)])
        assert len(set(charges))==2*len(disjoint)
        c+=1
assert c==48
tups=[]
for a,b in [((0,1),(2,3)),((2,3),(0,1))]:
    for x,y in [(a,a[::-1]),(a[::-1],a)]: # use x as actual outgoing ordering
        for z in [b,b[::-1]]: tups.append(x+z)
assert len(set(tups))==8
assert all(sum(i!=j for i,j in zip(a,b))>=2 for a,b in combinations(tups,2))
for j in range(4): assert Counter(t[j] for t in tups)==Counter({0:2,1:2,2:2,3:2})
print('1299 exact collision buckets, ordered charges and marginal counts',c)
# 1300 exact reflection obstruction and multi-clock polynomial annihilation
z=s.Integer(10)+s.I
num=s.expand(z**7-s.conjugate(z)**7)
assert num==2*s.I*6652099
assert (2*6652099)**2>101**7
B=s.Matrix([[3,2],[4,3]])
I=s.eye(2)
count=0
for exps in [(-3,-1,0,2),(-1,1),(0,),(-4,0,1),(0,2,4)]:
    for a0 in exps:
        for a in exps:
            P=I
            for b in exps:
                if b!=a0:P=P*(B**a-B**b)
            if a==a0:
                assert P.det()!=0 and P*P.adjugate()==P.det()*I
            else:assert P==s.zeros(2)
            count+=1
print('1300 exact no-reflection numerator, integer clock polynomials',count)
# 1301 elementary high-moment multiplier binomial bound checked for selected k.
for k in range(1,13):
    # sqrt8 <3, lambda=1/(24*k) is comfortably admissible
    lam=F(1,24*k)
    assert sum(F(comb(2*k,j))*lam**j*3**(j-2) for j in range(2,2*k+1))<1
# 1302 torsion inverse argument for actual B
for t in range(1,13):
    A=B.T**t-I
    assert A.det()!=0 and A*A.adjugate()==A.det()*I
print('1301 tensor moment guard, 1302 exact torsion periods PASS')
# 1303/1304 exponent strictness without tiny float cancellations
e=F(1,10**70);a=F(1,10**12)
assert -F(1,2)+F(11,20)*(F(3,2)*(1+e)-1)<-F(22,100)
for delta in [F(1),F(1,10),F(1,10**158)]:
    eps=a*delta/16
    assert eps<a*delta and 2*eps<a*delta and eps<F(1,20)
    assert eps+2*a<F(1,4) and 3*eps+1000*a<F(1,2)
    assert 2*eps+2000*a<1
print('1303 normalized HS time and 1304 supercritical strict exponent margins PASS')
# 1305 diagonal torus closure combinatorics.
c=0
for N in range(2,9):
    for i,j,k,l in product(range(N),repeat=4):
        zero=Counter((j,l))==Counter((k,i))
        a=(j==k and l==i); b=(j==i and l==k)
        assert zero==(a or b)
        assert (a and b)==(i==j==k==l)
        c+=1
print('1305 exact torus OTOC zero-character cases',c)
# 1304/1305 exact B powers preserve indefinite quadratic up to fixed factor in integer basis
Q=s.diag(2,-1)
assert B.T*Q*B==Q
# scalar quadratic cocycle symmetry (analogue in ordinary basis)
for l,k in product(product(range(-3,4),repeat=2),repeat=2):
    vec=s.Matrix(l); w=s.Matrix(k)
    f=lambda v:(v.T*Q*v)[0]
    D=f(vec)+f(w)-f(vec+w)
    assert D==f(w)+f(vec)-f(w+vec)
    assert D==f(B*vec)+f(B*w)-f(B*(vec+w))
print('1305 exact hyperbolic quadratic cocycle covariance 2401 tests PASS')
