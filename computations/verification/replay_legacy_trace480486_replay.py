"""Independent exact arithmetic checks for TRACE480–486; analytic proof is in review."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd, factorial
import random
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def mv(A,b):return tuple(sum(a*x for a,x in zip(r,b)) for r in A)
def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def inv(A):
    n=len(A);M=[list(map(F,row))+list(eye(n)[i]) for i,row in enumerate(A)]
    for i in range(n):
        k=next(k for k in range(i,n) if M[k][i])
        M[i],M[k]=M[k],M[i]
        d=M[i][i];M[i]=[x/d for x in M[i]]
        for k in range(n):
            if k!=i:
                z=M[k][i];M[k]=[x-z*y for x,y in zip(M[k],M[i])]
    return tuple(tuple(row[n:]) for row in M)
def power(A,m):
    r=eye(len(A))
    for _ in range(m):r=mul(A,r)
    return r
def center(v,N):return (v+N//2)%N-N//2
def omega(a,b):return a[0]*b[1]-a[1]*b[0]
# 480 scalar sign and rigorous actual-zero bracket independent bisection.
def bare(r):return 1-r**3/((1-r)*(1+r*r))
assert bare(F(4,5))==F(-23,41)
a,b=F(0),F(4,5)
for _ in range(162):
    c=(a+b)/2
    if bare(c)>0:a=c
    else:b=c
assert b-a<F(11,10**49)
assert bare(a)>F(1920,10**80) and bare(b)<-F(1920,10**80)
# 481 constants using exact rational bounds
assert F(10**7,25-7)*9==5*10**6
for rat in range(0,31):
    u=F(rat,32)
    for x in range(-rat,rat+1):
        re=F(x,32)
        assert (1-re)/(1-2*re+u*u)>=1/(1+u)
# 482 recurrence geometry: finite low-force pair successor, exact pair heights
ctr=0
for N in (101,103,111):
    B=4;D=2*B+1
    for a,b in product(range(-N//2+1,N//2+1),repeat=2):
        succ={center(6*b-a+r,N) for r in range(-B,B+1)}
        assert len(succ)==D
        for c in succ:
            assert abs(center(a-6*b+c,N))<=B
            assert max(abs(b),abs(c))<=7*max(abs(a),abs(b))+B
        ctr+=1
# 483 two independent phase frequencies primitive determinant of 2-row basis
assert F(-3,4)*F(1,4)-F(1,4)**2==F(-1,4)
# 484–486 exact deck and winding gauge at arbitrary odd N and both clock parities
rng=random.Random(480486)
cases=winding=alias=0
for C in [((3,-4),(-2,3)),((2,3),(1,2)),((5,2),(2,1)),((-3,4),(2,-3))]:
    a,b=C[0];c,d=C[1]
    assert a*d-b*c==1
    t=a+d;R=((a,-b),(-c,d))
    for m in range(1,13):
        Lt=tuple(tuple(t*int(i==j)-int(j==(i-1)%m)-int(j==(i+1)%m) for j in range(m)) for i in range(m))
        Lin=inv(Lt)
        h=gcd(abs(b),d**m-1)
        v=[d**(m-1-j) for j in range(m)]
        assert all(z%h==0 for z in mv(Lt,v))
        for N in [3,5,7,9,11,15]:
            if gcd(N,b)>1:continue
            D=[rng.randrange(N) for _ in range(m)]
            ld=mv(Lt,D);r=[center(x,N) for x in ld]
            Q=tuple(F(D[i],N)-mv(Lin,tuple(F(x,N) for x in r))[i] for i in range(m))
            w=mv(Lt,Q);assert all(z.denominator==1 for z in w)
            deck=(-sum(x*y for x,y in zip(v,w)))%h
            assert deck==(pow(N,-1,h)*sum(x*y for x,y in zip(v,r)))%h if h>1 else deck==0
            # Lift and propagate actual rational torus coordinates
            z=(Q[-1],(a*Q[-1]-Q[0])/b)
            zz=mv(power(R,m),z)
            diff=sub(zz,z)
            assert diff[0].denominator==1 and (b*diff[1]).denominator==1
            assert (int(b*diff[1])-deck)%h==0
            cases+=1
            # arbitrary signed input insertions; local integer source annihilates deck pairing
            H=[0]*m
            for j in range(m):
                k,l=rng.randrange(-40,41),rng.randrange(-40,41)
                H[j]-=l;H[(j+1)%m]+=b*k+d*l
            assert sum(x*y for x,y in zip(v,H))%h==0
            rc=[center(x,N) for x in H];wr=[(x-y)//N for x,y in zip(H,rc)]
            mod=(pow(N,-1,h)*sum(x*y for x,y in zip(v,rc)))%h if h>1 else 0
            assert mod==-sum(x*y for x,y in zip(v,wr))%h
            if mod:assert any(abs(x)>=F(N,2) for x in H)
            alias+=1
        if C!=((3,-4),(-2,3)):continue
        # n integer character, exactly all cyclic equations and endpoint gauge.
        n=[rng.randrange(-10,11) for _ in range(m)];theta=mv(Lin,n)
        s=[(b*theta[j],d*theta[j]-theta[(j-1)%m]) for j in range(m)]
        wprime=[(x,-y) for x,y in s]
        for j in range(m):
            assert mv(C,sub(s[j],(0,n[j])))==s[(j+1)%m]
            assert mv(R,add(wprime[j],(0,n[j])))==wprime[(j+1)%m]
        Rm=power(R,m);Lm=power(C,m)
        orig=wprime[0];uhat=[sub(wprime[j%m],mv(power(R,j),orig)) for j in range(m+1)]
        assert all(v.denominator==1 for u in uhat for v in u)
        g=[add(uhat[j],(0,n[j%m])) for j in range(m+1)]
        assert all(mv(R,g[j])==uhat[j+1] for j in range(m))
        seam=sub(g[m],g[0]);kk=sub(s[0],mv(Lm,s[0]))
        assert seam==(kk[0],-kk[1])
        Dm=tuple(tuple(Lm[i][j]-int(i==j) for j in range(2)) for i in range(2))
        Dinv=inv(Dm)
        for k in product(range(-2,3),repeat=2):
            A=mv(Dinv,k)
            rhs=sum(n[j]*mv(power(C,j),A)[0] for j in range(m))
            lhs=-omega(k,s[0])
            assert rhs==lhs
            assert (lhs+omega(k,mv(Lm,s[0]))).denominator==1
            winding+=1
# 485 strict raw alias and cardinality constants
tau=F(1,10**80);delta=F(1,10**75)
assert delta/36-4*tau*52*3>delta/50
assert F(68,25)**173<2*10**75
assert F(12,5)-4*tau*52*2*10**75>F(239,100)
def explow(x,m=24):return sum(x**j/factorial(j) for j in range(m+1))
assert explow(F(177,100))>F(582843,100000)
assert F(177,100)*F(27,10)/2==F(4779,2000)<F(239,100)
print("PASS: rational N=3 sign bracket, 481 accretivity tests;",ctr,"prefix pair-state rows;",cases,"deck lifts,",alias,"raw lattice tests,",winding,"exact gauge/character identities.")
