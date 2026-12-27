#!/usr/bin/env python3
"""Independent finite guard for TRACE1550. Standard library only, no repo writes.
Rational wrapped mark and Campbell identities are exact on finite grid torus;
numerical smooth alias/cone controls are diagnostic, not proof of weak asymptotic.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import random,math,cmath,collections
R=random.Random(1550); mchecks=camp=cone=alias=cmp=0
# Grid units q per unfolded unit. Include duplicates, wrapping, very short period.
for _ in range(120):
    n=R.randrange(1,10); t=R.randrange(1,12); q=t*R.randrange(2,7); M=n*q; d=M//t
    X=[R.randrange(M) for i in range(n)]
    if n>1 and _%3==0: X[1]=X[0]
    # Compact beta on [-2,2], exact unit plateau [-1,1].
    def b(x):return max(F(0),min(F(1),2-F(abs(x),q)))
    def f(x):return max(F(0),1-F(abs(x),q))
    def shifts(x,radius):
        return [v for k in range(-4*q//M-3,4*q//M+4) if abs(v:=x+k*M)<=radius*q]
    # F=1/(1+weighted local count); F_empty=1. Exact discretized partition
    # by all rooted label/copy displacements; grouped coefficient in s+x mod M.
    raw=[]; mark=[F(0) for i in range(M)]
    for y in range(M):
        bs=sum((b(z) for x in X for z in shifts(y-x,2)),F(0));fs=sum((f(z) for x in X for z in shifts(y-x,1)),F(0)); raw.append(1/(1+fs)-1)
        den=max(F(1),bs)
        for x in X:
            for z in shifts(y-x,2): mark[(x+z)%M]+=b(-z)*raw[-1]/den
        assert raw[-1]==mark[y]
        if fs>0:assert bs>=1
        mchecks+=1
    assert raw==mark
    # All m not divisible by M: grouped Fourier weights identical; constant F0 contributes zero.
    for m in {1,2,3,d,t,M-1}:
        if m%M:
            c1=sum(complex(a)*cmath.exp(-2j*math.pi*m*j/M) for j,a in enumerate(raw))/M
            c2=sum(complex(a)*cmath.exp(-2j*math.pi*m*j/M) for j,a in enumerate(mark))/M
            assert abs(c1-c2)<1e-14; mchecks+=1
    # Exact Campbell partition unity w at all copies, distinguish labels by tags.
    w=lambda v:max(F(0),1-abs(v))
    for i,x in enumerate(X):
        a=F(x,d); summed=sum((w(a-j) for j in range(-2,t+3)),F(0));assert summed==1
        total=F(0)
        for j in range(t):
            for k in range(-4,5):total+=w(F(x-j*d+k*M,d))
        assert total==1
        # weighted joint label test h periodic and arbitrary root tag (tag=i+1).
        h=F(1)+(F(x%d,d)-F(1,2))**2
        assert F(i+1,t)*F(q,d)*total*h==F(i+1,n)*h
        camp+=3
# Numerical alias identity and analytic derivative/cone checks on smooth Laplace tests.
for _ in range(25):
    n=R.randrange(3,10); t=R.randrange(1,7); D=n/t; m=256*t; X=[R.random()*n for i in range(n)];a=.55+R.random()*.4;L=2*a
    def phi(x):return max(0.,1-(x/a)**2)**2
    # max |phi'| = 8/(3 sqrt(3) a), use safe exact upper.
    K=(2/a)*(L+D)
    g=[]
    for j in range(m):
        y=n*j/m; g.append(math.exp(-sum(phi(((x-y+n/2)%n)-n/2) for x in X)))
    c=[sum(g[j+256*l] for l in range(t))/t for j in range(256)];p=R.random();H=max(abs(x-p) for x in c);E=sum((x-p)**2 for x in c)/256
    for j in range(256):assert abs(c[(j+1)%256]-c[j])<=K*D/256+1e-13;cone+=1
    lb=2*(H**3-max(0.,H-K*D/2)**3)/(3*K*D)
    # discrete Riemann sum error for 2|c-p|K Lipschitz bound.
    assert E+2*K*D/256>=lb;cone+=1
    for k in range(-12,13):
        z1=sum(x*cmath.exp(-2j*math.pi*k*j/256) for j,x in enumerate(c))/256
        z2=sum(x*cmath.exp(-2j*math.pi*k*t*j/m) for j,x in enumerate(g))/m
        assert abs(z1-z2)<1e-13;alias+=1
# Explicit calibration and comparator exact geometry for all five singleton choices.
assert 1-F(3585,100000)*F(41,5)==F(70603,100000)
assert math.exp(-4)+math.exp(-10)<.0184
for which in range(5):
    for t0 in [F(i,80) for i in range(81)]:
        X=[]
        for tooth in range(5):
            s=5 if tooth==which else 4;base=F(41,5)*tooth
            X.extend([(base+2*t0,True)]*2+[(base+2+2*t0,True)]*2)
            X.extend([(base+4+F(21,5)*(j+t0)/s,False) for j in range(s)])
        assert len(X)==41 and sum(u for x,u in X)==20
        U=sorted(set(x for x,u in X))
        # Adjacent inter-tooth gap in same block and internal positive spacings.
        assert min(y-x for x,y in zip(U,U[1:]))>=F(21,25)
        for x,u in X:
            mark=min(F(1),max(F(0),sum((max(F(0),1-10*abs(x-y)) for y,v in X),F(0))-1))
            assert mark==(1 if u else 0)
        cmp+=len(X)+3
assert math.sin(math.pi*20/41)/math.pi>.318
assert math.sin(math.pi*20/41)/math.pi-1/41>.29
print('PASS: exact discretized periodic marked/Fourier regrouping',mchecks,'exact Campbell',camp,'smooth cone/derivative',cone,'nonlinear comb Fourier aliases',alias,'rational comparator/mark',cmp,'calibration and boundary constants PASS')
