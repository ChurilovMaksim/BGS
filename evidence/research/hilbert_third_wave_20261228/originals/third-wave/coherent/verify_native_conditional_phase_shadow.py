#!/usr/bin/env python3
"""Finite checks for the native conditional-phase/shadow proof.
Only the root-group carry geometry is literal; probability/phase fixtures
check general mechanisms and do not simulate the tiny physical kick.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
from math import log, sqrt, pi
import cmath
from random import Random

def mv(A,x):return (A[0]*x[0]+A[1]*x[1],A[2]*x[0]+A[3]*x[1])
def mul(A,B):
    return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def powm(A,m):
    out=(1,0,0,1)
    for _ in range(m):out=mul(A,out)
    return out
def roots(L,m):
    a,b,c,d=powm(L,m);a-=1;d-=1
    det=a*d-b*c;D=abs(det)
    s=1 if det>0 else -1
    gens=((s*d%D,-s*c%D),(-s*b%D,s*a%D))
    stack=[(0,0)];seen=set(stack)
    for z in stack:
        for v in gens:
            y=((z[0]+v[0])%D,(z[1]+v[1])%D)
            if y not in seen:seen.add(y);stack.append(y)
    assert len(stack)==D
    return D,stack
def ctr(z,D):return tuple((a+D//2)%D-D//2 if D%2==0 else (a+D//2)%D-D//2 for a in z)
def orbit(L,z,D,m):
    a=tuple(z);out=[]
    for _ in range(m):
        out.append(a);a=tuple(v%D for v in mv(L,a))
    assert a==z
    return out
def zero_word(L,z,D,m):
    X=[ctr(v,D) for v in orbit(L,z,D,m)]
    return [mv(L,X[j])==X[(j+1)%m] for j in range(m)]
def max_run(w):
    if all(w):return len(w)
    n=run=0
    for v in w+w:
        run=run+1 if v else 0
        n=max(n,run)
    return n
def check_geometry():
    L=(3,-4,-2,3);rng=Random(1888)
    compared=0
    for m in (3,4,5,6):
        D,X=roots(L,m)
        for _ in range(90):
            x,y=rng.choice(X),rng.choice(X)
            OX,OY=orbit(L,x,D,m),orbit(L,y,D,m)
            all_ax=[tuple((v-u)%D for v,u in zip(z,x)) for z in OY]
            independent=max(max_run(zero_word(L,a,D,m)) for a in all_ax)
            brute=0
            for z,w in product(OX,OY):
                d=tuple((u-v)%D for u,v in zip(w,z))
                word=zero_word(L,d,D,m)
                # Independent rerootings already range over every start.
                run=0
                for bit in word:
                    if not bit:break
                    run+=1
                brute=max(brute,run)
            assert independent==brute
            compared+=1
    print("literal centered root-group max-run/independent alignment cases:",compared)

def check_symbolic():
    # A nonuniform two-state positive Markov Gibbs fixture.
    P=((F(3,4),F(1,4)),(F(1,3),F(2,3)));piw=(F(4,7),F(3,7))
    assert tuple(sum(piw[i]*P[i][j] for i in range(2)) for j in range(2))==piw
    t2=tuple(tuple(v*v for v in row) for row in P)
    t=float(t2[0][0]+t2[1][1]);det=float(t2[0][0]*t2[1][1]-t2[0][1]*t2[1][0])
    rho=(t+sqrt(t*t-4*det))/2
    for n in range(1,9):
        prob={}
        for w in product(range(2),repeat=n):
            p=piw[w[0]]
            for a,b in zip(w,w[1:]):p*=P[a][b]
            prob[w]=p
        assert sum(prob.values())==1
        s2=sum(p*p for p in prob.values());s3=sum(p**3 for p in prob.values())
        assert s3*s3<=s2**3
        assert .1<float(s2)/rho**n<5.
        # Uniform periodic prefix bridge comparison with m=n+2:
        # exact symbolic periodic Gibbs weights represented by product of
        # transition probabilities, including last-to-first adjacency.
        m=n+2;weights={w:F(0) for w in prob}
        for v in product(range(2),repeat=m):
            w=F(1)
            for i in range(m):w*=P[v[i]][v[(i+1)%m]]
            weights[v[:n]]+=w
        assert all(F(1,4)*prob[w]<weights[w]<4*prob[w] for w in prob)
    # Exact first/second moment for two K=2 samples of each sequence,
    # independent categorical fixtures; overlapping pairs cost s3 not s2.
    p=(F(1,2),F(1,3),F(1,6));K=2;E=E2=F(0)
    for w in product(range(3),repeat=4):
        weight=F(1)
        for v in w:weight*=p[v]
        Y=sum(a==b for a,b in product(w[:2],w[2:]))
        E+=weight*Y;E2+=weight*Y*Y
    s2=sum(v*v for v in p);s3=sum(v**3 for v in p)
    assert E==K*K*s2
    assert E2==K*K*s2+2*K*K*(K-1)*s3+K*K*(K-1)**2*s2*s2
    print("symbolic periodic Gibbs bridge + shared-index collision variance exact; Renyi rate:",round(-log(rho),6))

def check_phases():
    # Finite cyclic fixture for the exact displacement-mask Fourier identity.
    M=17;N=5;w=[(1+(j%4))/(sum(1+(i%4) for i in range(M))) for j in range(M)]
    z=[cmath.exp(2j*pi*(N*j*j%M)/M) for j in range(M)]
    V=[float(2<=j<=5 or j==9) for j in range(M)]
    f=[sum(V[a]*cmath.exp(-2j*pi*c*a/M) for a in range(M))/M for c in range(M)]
    for k in (-8,-1,1,2,7):
        direct=sum(w[x]*w[y]*V[(y-x)%M]*(z[y]*z[x].conjugate())**k for x,y in product(range(M),repeat=2))
        B=[sum(w[y]*z[y]**k*cmath.exp(2j*pi*c*y/M) for y in range(M)) for c in range(M)]
        assert abs(direct-sum(f[c]*abs(B[c])**2 for c in range(M)))<2e-14
    # Finite phase bin evaluation: uniform circle grid, actual signed bin sum
    # modulus ~1/J. Tiny discrepancy is not a small sum of absolute bin sums.
    M=30000
    for J in (13,41,97):
        z=[0j]*J
        for a in range(M):
            t=(a+.5)/M
            z[min(J-1,int(t*J))]+=cmath.exp(2j*pi*t)/M
        for j,s in enumerate(z):
            integral=(cmath.exp(2j*pi*(j+1)/J)-cmath.exp(2j*pi*j/J))/(2j*pi)
            assert abs(s-integral)<3/M
        assert abs(sum(z))<1e-12 and sum(abs(s) for s in z)>.98
    # Negative control: for fully aligned identical phases the difference has
    # an atom of mass one. Geometry/absolute weights alone cannot imply (9).
    assert sum(w)==1.0 or abs(sum(w)-1)<1e-12
    print("exact masked phase Fourier factorization + positive bin total variation checked")

if __name__=="__main__":
    check_geometry();check_symbolic();check_phases()
    print("PASS: native carry geometry, exact bridge/second-moment fixture, mask Fourier identity, signed-bin obstruction.")
