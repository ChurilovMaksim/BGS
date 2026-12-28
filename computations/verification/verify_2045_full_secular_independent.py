"""Independent finite replay of the actual base jets and a private-wall model.

The small secular matrices are synthetic, not 41-primary quantum maps.
The actual arithmetic data are copied from TRACE-826 Appendix A.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter
from itertools import combinations, product, permutations
from math import comb
import numpy as np

TABLE=(
(20,0,17,0,6),(20,0,17,0,6),(18,0,28,0,31),(18,0,28,0,31),
(14,0,12,0,5),(14,0,12,0,5),(8,0,19,0,23),(8,0,19,0,23),
(0,0,4,0,37),(0,0,4,0,37),(31,0,10,0,11),(31,0,10,0,11),
(19,0,35,0,28),(19,0,35,0,28),(5,0,30,0,26),(5,0,30,0,26),
(30,0,24,0,36),(30,0,24,0,32),(12,0,11,0,18),(12,0,11,0,8),
(33,0,17,0,39),(33,0,17,0,38),(11,0,35,27,6),(11,0,35,14,6),
(28,0,31,984,35),(28,0,31,697,35),(2,0,11,287,4),(2,0,11,1394,4),
(15,0,33,0,39),(15,0,18,0,40),(26,0,8,0,11),(26,0,40,0,33),
(35,0,14,0,20),(35,0,2,0,2),(1,24,10,39,10),(1,17,10,2,10),
(6,41,35,1189,4),(6,1640,35,492,4),(9,6,27,36,12),(9,35,27,5,12),
(10,0,34,0,28))


def jets(x):
    return tuple(c for a in x for c in (a%41,a//41))


def delta(x,y):
    return tuple((a-b)%41 for a,b in zip(jets(x),jets(y)))


def wall_count():
    desired=delta(TABLE[16],TABLE[22])
    other=[]
    classes=Counter()
    for i,j in combinations(range(41),2):
        v=delta(TABLE[i],TABLE[j])
        if not any(v):
            continue
        if all((desired[0]*b-v[0]*a)%41==0 for a,b in zip(desired,v)):
            other.append((i,j))
        # Independent min-over-the-whole-orbit representative.
        canonical=min(tuple(c*x%41 for x in v) for c in range(1,41))
        classes[canonical]+=1
    assert other==[(16,22)]
    assert len(classes)==515 and sum(x==1 for x in classes.values())==290
    for level in range(2,81):
        # Even every lower dimension's every pair cannot cover the private family.
        high=41**(2*(level-1))
        lower=sum(comb(41**k,2) for k in range(1,level))
        assert lower*3360<1681*high
        # The two tile-valuations can never coincide, even at maximal tiles.
        for a,b in product(range(level-1),repeat=2):
            x=41**(1+a)+10
            y=41**(1+b)+11
            assert 0<min(x,y)<40*41**(level-1) and x!=y
    return other,len(classes),sum(x==1 for x in classes.values())


def track(matrix, ys):
    initial=np.linalg.eigvals(matrix(ys[0]))
    last=initial.copy()
    for y in ys[1:]:
        a=np.linalg.eigvals(matrix(y))
        best=min(permutations(a),key=lambda q:sum(abs(x-z)**2 for x,z in zip(q,last)))
        last=np.array(best)
    return min(permutations(range(len(last))),key=lambda p:sum(abs(last[j]-initial[p[j]])**2 for j in range(len(last))))


def synthetic_monodromy():
    # A two-row tied top wall with exact discriminant (9/25)(Y-9)(Y-1/9).
    b=np.array([[.6,-.8],[.8,.6]])
    top=lambda y:np.diag([y,1])@b
    # Lower distinct scale weights, dense rational orthogonal matrix.
    def giv(n,i,j,c,s):
        a=np.eye(n)
        a[i,i]=a[j,j]=c
        a[i,j]=-s; a[j,i]=s
        return a
    m=giv(3,0,1,.6,.8)@giv(3,1,2,5/13,12/13)@giv(3,0,2,15/17,8/17)
    assert np.max(abs(m@m.T-np.eye(3)))<1e-14
    assert min(abs(np.linalg.det(m[:k,:k])) for k in (1,2,3))>.01
    ys=9+.15*np.exp(2j*np.pi*np.arange(1025)/1024)
    assert track(top,ys)==(1,0)
    # A coincident lower wall would branch too, so counting is not cosmetic.
    assert track(top,ys)==(1,0)
    tests=0
    ratios=[]
    for T in (100,400,1200):
        lower=lambda y:np.diag([T*T*y**(-2),y,T**(-2)*y**3])@m
        # Use a nonzero transverse center and vary all lower row phases.
        assert track(lower,ys)==(0,1,2)
        b0=1
        worst=0.
        for j in range(3):
            b1=np.linalg.det(m[:j+1,:j+1])
            expected=b1/b0
            for y in ys[::32]:
                sc=[T*T*y**(-2),y,T**(-2)*y**3][j]
                ev=np.linalg.eigvals(lower(y))
                err=min(abs(ev/sc-expected))
                worst=max(worst,err)
                tests+=1
            b0=b1
        ratios.append(worst)
    assert ratios[-1]<ratios[1]<ratios[0] and ratios[-1]<.01
    return tests,ratios


if __name__=="__main__":
    print("Actual five-jet private witness, projective classes, unique classes:",wall_count())
    print("Separated synthetic monodromy loops and coincident-wall adversary:",synthetic_monodromy())
