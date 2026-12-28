"""Finite exact or numerical scoped verification, not the analytic theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product, permutations
from fractions import Fraction as Q
from math import gcd
from collections import Counter

def cmul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def csub(a,b):
    return(a[0]-b[0],a[1]-b[1])
def cpow(a,m):
    if m<0:
        assert a[0]*a[0]+a[1]*a[1]==1
        return cpow((a[0],-a[1]),-m)
    o=(Q(1),Q(0))
    for _ in range(m):o=cmul(o,a)
    return o
def charge(ls,v):
    a=(Q(1),Q(0))
    for z,b in zip(ls,v):a=cmul(a,cpow(z,b))
    return a
def nrm2(a):return a[0]**2+a[1]**2

n=0
for N in range(2,7):
    for u in product(range(-2,3),repeat=N):
        if len(set(u))<=1:continue
        R=sum(abs(x) for x in u)
        a=max(0,-min(u));p=sum(u)+N*a
        # exact orbit size from multinomial, avoid enormous enumeration.
        from math import factorial
        D=factorial(N)
        for k in Counter(u).values():D//=factorial(k)
        assert D<=N**R
        assert p>=0 and p<=N*R+R
        F=N**(2*R);J=(2*N+1)*R*F
        assert D*max(N*a,p)<=J
        assert D*D*(N*a+p)<=J
        n+=1
print("exact finite degree checks, profiles:",n)

# Deliberately use nonphysical exact rational unit-circle roots; only
# determinant factor identity is checked, not native nonvanishing.
roots=[(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13)),(Q(8,17),Q(15,17)),(Q(7,25),Q(24,25))]
other=[(z[1],z[0]) for z in reversed(roots)]
detx=charge(roots,[1]*4);dety=charge(other,[1]*4)
count=0
for u in ((-2,0,1,2),(-2,-2,0,0),(0,0,0,1),(3,3,3,1),(-1,1,-1,1),(2,-2,2,-2)):
    a=max(0,-min(u))
    O=set(permutations(u))
    A=cpow(detx,a);B=cpow(dety,a)
    for v in O:
        lx=charge(roots,v);xpos=charge(roots,[t+a for t in v])
        assert nrm2(csub(A,xpos))==nrm2(csub((Q(1),Q(0)),lx))
        for w in O:
            my=charge(other,w);ypos=charge(other,[t+a for t in w])
            assert nrm2(csub(cmul(A,ypos),cmul(B,xpos)))==nrm2(csub(my,lx))
            count+=1
print("exact rational determinant-factor floor checks:",count)
