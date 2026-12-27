if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from random import Random
from math import gcd,isqrt
def mul(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)
def mpow(A,n):
    R=((1,0),(0,1))
    while n:
        if n&1:R=mul(R,A)
        A=mul(A,A);n//=2
    return R
def mpair(a,b):return a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def pell(p):
    a,b=1,0
    for _ in range(p): a,b=mpair((a,b),(1,1))
    return a,b
def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mv(A,v): return tuple(sum(a*b for a,b in zip(row,v)) for row in A)
def trans(A):return tuple(zip(*A))
A=((3,4),(2,3)); I=((1,0),(0,1)); Ai=((3,-4),(-2,3))
rng=Random(12345);count=0
for p in range(3,102,2):
    if not prime(p):continue
    h,y=pell(p); Ap=mpow(A,p)
    C=tuple(tuple(Ap[i][j]-I[i][j] for j in range(2)) for i in range(2))
    assert det(C)==-4*h*h and all(x%h==0 for row in C for x in row)
    B=tuple(tuple(x//h for x in row) for row in C)
    assert det(B)==-4
    # transfer coordinate y -> (Tr y,Tr lambda y) conjugates multiplication λ
    # S is multiplication λ in coordinates (a,b). Trace-coordinate companion is different.
    H=((2,0),(6,8)); Ccomp=((0,1),(-1,6))
    assert mul(H,A)==mul(Ccomp,H) and gcd(det(H),h)==1
    # exact dual cyclic path criterion.
    # B^{-T} lattice = v with B^T v integer.
    ApT=trans(Ap);BT=trans(B);CT=trans(C); AiT=trans(Ai)
    for _ in range(50):
        ks=[(rng.randrange(-4,5),rng.randrange(-4,5)) for _ in range(p)]
        # central sum h-divisibility
        s=tuple(sum(mv(mpow(trans(A),i),ks[i])[j] for i in range(p)) for j in range(2))
        # unique D0 solves (A^{Tp}-I)D0=s; Dp=D0
        T=CT; inv=((T[1][1],-T[0][1]),(-T[1][0],T[0][0]))
        D0=tuple(F(x,det(T)) for x in mv(inv,s))
        D=D0
        for k in ks:D=mv(AiT,tuple(D[j]+k[j] for j in range(2)))
        assert D==D0
        assert all(x.denominator==1 for x in mv(BT,D0))==all(x%h==0 for x in s)
        count+=1
print("exact periodic index, conjugacy and cyclic dual path checks",count)
# check sign/conductor level non-coprime inheritance counterexample: q=7, c=q, d=q², e=q.
# Use h=49, nu0=1, y'=unit (taken as 1 to test arithmetic), exact class sums group ring.
# For c=q, q² | h: complete units applied at c (unsaturated).
# For d=q² saturated: j≠-nu0/2 mod q; beta=e*beta' => Nbeta=q²Nbeta' => all phases 1.
q=7;h,y=pell(21);c=q;d=q*q;e=q;nu0=40956295
assert h%(q*q)==0 and h%(q**3)!=0 and gcd(nu0,2*h)==1 and (8*nu0-2)%(2*h)==0 and gcd(y,q)==1
Wc=tuple(F(sum(pow(j*y,-1,c)%c==a for j in range(1,c)),c*c) for a in range(c))
valid=[j for j in range(1,d) if gcd(j,d)==1 and (nu0+(2*h//d)*j)%q!=0]
assert len(valid)==q*(q-2)
Wd=tuple(F(len(valid),d*d) if a==0 else F(0) for a in range(c))
# evaluate at primitive c-th roots: Wc nontrivial sum = -1/q²; Wd positive q(q−2)/d². Not any positive inheritance factor.
assert sum(Wc[1:])==F(q-1,q*q) and len(set(Wc[1:]))==1
assert Wc[1]==F(1,q*q) and Wc[0]==0 and Wd[0]==F(q-2,q**3)>0
print("non-coprime conductor inheritance sign counterexample actual m=21,q=7: Wc=-1/49, Wd=5/343")
# rational theta and slow-orbit rates.
target=F('1.28359');mu=F('1.9154712');dlo=F('.00810')
assert ((1-dlo/2)*target/mu)**30 < F('5.4e-6')
assert ((1-F('.008108')/2)*target/mu)**30 > F('5.39e-6')
lamlo=F('5.82842712474619')
assert (lamlo-3)**2<8
assert F('1.9154753')**3 < lamlo*F('1.0644')**3
assert F('1.9154753')*target<F('2.4586893')
assert F('1.6677')*F('1.4742')<F('2.4586893')
print("theta outward 5.4e-6, spectral rate cube margin, family product margins exact")
