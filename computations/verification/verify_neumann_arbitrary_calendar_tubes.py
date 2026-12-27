"""Finite exact or numerical scoped verification, not the analytic theorem."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from collections import deque
from itertools import product
import random

L=((3,-4),(-2,3))
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(2)) for i in range(2))
def mp(A,t):
    B=((1,0),(0,1))
    for _ in range(t):B=mm(A,B)
    return B
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def center(x):return tuple(a-((a+Q(1,2))//1) for a in x)
def torus(x):return tuple(a%1 for a in x)
def sup(x):return max(map(abs,x))
def orbit(x,h):
    a=x; ys=[torus(x)]
    for _ in range(h):a=torus(mv(L,a));ys.append(a)
    return ys
def grid(m):
    B=mp(L,m);A=((B[0][0]-1,B[0][1]),(B[1][0],B[1][1]-1))
    d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
    M=abs(d)
    v=((A[1][1],-A[1][0]),(-A[0][1],A[0][0]))
    gen=[tuple(y%M for y in x) for x in v]
    points={(0,0)};q=deque(points)
    while q:
        x=q.popleft()
        for g in gen:
            z=tuple(y%M for y in add(x,g))
            if z not in points:points.add(z);q.append(z)
    assert len(points)==M
    return M,[tuple(Q(y,M) for y in x) for x in sorted(points)]

def check_tubes():
    rng=random.Random(2741)
    rho=Q(1,100) # Enlarged rational test radius still 16rho<1.
    n=0
    for m in range(3,6):
        M,pts=grid(m)
        for h in range(1,m):
            for _ in range(5):
                ast=rng.choice(pts)
                parent=orbit(ast,h)
                centers=[torus(add(z,(rho*Q(rng.randrange(-4,5),4),rho*Q(rng.randrange(-4,5),4)))) for z in parent]
                e=[center(sub(a,b)) for a,b in zip(centers,parent)]
                assert all(sup(t)<=rho for t in e)
                powers=[mp(L,t) for t in range(h+1)]
                for a in pts:
                    x0=center(sub(a,ast))
                    actual=all(sup(center(sub(z,b)))<=rho for z,b in zip(orbit(a,h),centers))
                    linear=all(sup(sub(mv(B,x0),d))<=rho for B,d in zip(powers,e))
                    assert actual==linear
                    # Exact integer threshold rounding.
                    X=tuple(int(x*M) for x in x0)
                    assert tuple(Q(x,M) for x in X)==x0
                    from math import ceil,floor
                    rounded=all(all(ceil(M*(d[i]-rho))<=mv(B,X)[i]<=floor(M*(d[i]+rho)) for i in range(2)) for B,d in zip(powers,e))
                    assert linear==rounded
                    n+=1
    print("actual periodic-grid arbitrary tube equivalence checks",n)

# Rational convex fan: strict outer edges and previous spoke, exactly as proof.
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def orient(a,b,c):return cross(sub(b,a),sub(c,a))
def clip(poly,A,B,C):
    # Ax+By<=C
    out=[]
    def f(x):return A*x[0]+B*x[1]-C
    for k,p in enumerate(poly):
        q=poly[(k+1)%len(poly)];u=f(p);v=f(q)
        if u<=0:out.append(p)
        if u*v<0:
            s=u/(u-v);out.append(tuple(a+s*(b-a) for a,b in zip(p,q)))
    return out
def prune(poly):
    changed=True
    while changed and len(poly)>=3:
        changed=False
        for i in range(len(poly)):
            if orient(poly[i-1],poly[i],poly[(i+1)%len(poly)])==0:
                poly.pop(i);changed=True;break
    return poly
def fan_tests():
    r=random.Random(44);n=0
    for case in range(40):
        poly=[(Q(0),Q(0)),(Q(19),Q(0)),(Q(19),Q(19)),(Q(0),Q(19))]
        for _ in range(9):
            b1,b2=r.randrange(-6,7),r.randrange(-6,7)
            if b1 or b2:poly=clip(poly,b1,b2,Q(9*b1+9*b2+r.randrange(10,55)))
            if len(poly)<3:break
        poly=prune(poly)
        if len(poly)<3:continue
        for x in product(range(20),repeat=2):
            inside=all(orient(poly[i],poly[(i+1)%len(poly)],x)>0 for i in range(len(poly)))
            count=0
            for i in range(1,len(poly)-1):
                tests=[orient(poly[0],poly[i],x),orient(poly[i],poly[i+1],x),orient(poly[i+1],poly[0],x)]
                # Outer edge 2 and previous spoke strict; first spoke outer
                # at i=1. Final spoke on outer boundary for last triangle.
                valid=tests[0]>0 and tests[1]>0 and (tests[2]>0 if i==len(poly)-2 else tests[2]>=0)
                count+=valid
            assert count==int(inside)
            n+=1
    print("rational strictly-open convex fan partition checks",n)

check_tubes()
fan_tests()
