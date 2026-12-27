"""Independent exact scalar, deck, register, Dirichlet and reset guards."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import factorial, gcd, comb
from itertools import product
from collections import Counter
import random
def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def inv(A):
    n=len(A);M=[list(map(F,row))+list(eye(n)[i]) for i,row in enumerate(A)]
    for i in range(n):
        k=next(k for k in range(i,n) if M[k][i]);M[i],M[k]=M[k],M[i]
        d=M[i][i];M[i]=[v/d for v in M[i]]
        for k in range(n):
            if k!=i:
                z=M[k][i];M[k]=[x-z*y for x,y in zip(M[k],M[i])]
    return tuple(tuple(row[n:]) for row in M)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def mv(A,b):return tuple(sum(a*x for a,x in zip(row,b)) for row in A)
def center(a):return a-((a+F(1,2)).numerator//(a+F(1,2)).denominator)
def cutoff(n,N):return n%N # not used
lambdalo=F(582842712474619,10**14);lambdahi=F(582842712474620,10**14)
# 494 strict summability constants, correct standard circular complex variance convention.
R=1+F(1,16000);vartheta=1-F(1,8000)
assert R*vartheta<1 and R**4*lambdahi<25 and R**6<5
# 495 weighted Lie path majorants and scalar margins.
tau=F(1,10**80)
assert 9*F(1,10**6)*50*4<F(1,2)
assert 2*F(1,10**6)*50*4*7 <F(3,1000)
assert F(1,20)-F(3,1000)>=F(1,25)
assert F(1415,1000)/800 <F(2,1000)
# 496 exact Weyl rebasing sign cocycle.
def sig(a,b):return a[0]*b[1]-a[1]*b[0]
def Wprod(v,b,N):return -sig(v,b)%(2*N)
def reb(v,n,N):return (v[0]*n[1]+v[1]*n[0]+N*n[0]*n[1])%2
nweyl=0
for N in [3,5,7,9]:
    for v,b,n in product(product(range(-1,2),repeat=2),repeat=3):
        vn=(v[0]+N*n[0],v[1]+N*n[1])
        assert (Wprod(vn,b,N)+N*reb(add(v,b),n,N)-Wprod(v,b,N)-N*reb(v,n,N))%(2*N)==0
        nweyl+=1
# 497 exact cyclic lift/register with canonical centered lifts.
T=((3,-4),(-2,3));reg=0
def powmat(A,m):
    B=eye(2)
    for _ in range(m):B=tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    return B
for m in range(1,13):
    M=powmat(T,m);J=inv(tuple(tuple(M[i][j]-int(i==j) for j in range(2)) for i in range(2)))
    for v in product(range(-3,4),repeat=2):
        a=tuple(map(center,mv(J,v)));As=[a]
        for j in range(1,m):As.append(tuple(map(center,mv(T,As[-1]))))
        assert tuple(map(center,mv(T,As[-1])))==a
        Q=[a[0] for a in As]
        w=[6*Q[j]-Q[j-1]-Q[(j+1)%m] for j in range(m)]
        b=[sub(As[(j+1)%m],mv(T,As[j])) for j in range(m)]
        assert all(x.denominator==1 and abs(x)<4 for x in w)
        assert all(x[0].denominator==1 and abs(x[0])<4 for x in b)
        k=[int(x[0])%4 for x in b]
        for j in range(m):
            assert w[(j+1)%m]==3*b[j][0]+4*b[j][1]-b[(j+1)%m][0]
            assert k[(j+1)%m]==(3*k[j]-w[(j+1)%m])%4
            if w[(j+1)%m]==0:assert (b[j]!=(0,0))==(k[j]!=0)
        sigma=sum(x!=(0,0) for x in b)
        assert 2*sigma>=sum(x!=0 for x in w) and sigma>=sum(x!=0 for x in k)
        reg+=1
# 498/499 exact Dirichlet recurrence, integer-lift selector and sharp bare cutoff.
u=[0,1]
for j in range(2,35):u.append(6*u[-1]-u[-2])
arcs=0;resets=0
rng=random.Random(494500)
for l in range(2,11):
    L=tuple(tuple(6*int(i==j)-int(i==j-1)-int(i==j+1) for j in range(l-1)) for i in range(l-1));G=inv(L)
    for N in (3,5,7,9):
        for A,B in product(range(-N+1,N),repeat=2):
            # sample residues as entire orbit of the congruence class when small
            for t in range(min(u[l],12)):
                h=tuple(F(u[l-j]*A+u[j]*(B+N*t),u[l]) for j in range(1,l))
                assert all(v.denominator==1 for v in h)==((u[l-1]*A+B+N*t)%u[l]==0)
                arcs+=1
            H=[rng.randrange(-5,6) for _ in range(l-1)]
            d1=F(u[l-1]*A+B+sum(u[l-j]*H[j-1] for j in range(1,l)),u[l])
            d=[F(A),d1]
            for j in range(1,l):d.append(6*d[-1]-d[-2]-H[j-1])
            assert d[-1]==B
            q=[F(u[l-j]*A+u[j]*B,u[l]) for j in range(1,l)]
            assert tuple(d[1:l])==add(tuple(q),mv(G,H))
            arcs+=1
    # sharp integer homogeneous endpoints minimum through middle parametrization
    k=l//2
    if l%2==0:
        C=u[k+1]-3*u[k];pred=u[k]
        val=min(max(abs(C*t-u[k]*s),abs(C*t+u[k]*s)) for t,s in product(range(-3,4),repeat=2) if t or s)
    else:
        a,b=u[k+1],u[k];pred=a-b
        val=min(max(abs(a*t-b*s),abs(a*s-b*t)) for t,s in product(range(-3,4),repeat=2) if t or s)
    assert val==pred
# Green patch: independently verify representative envelopes for multiindices
# at length enough for h>=2 and exact split lift. Avoid enormous matrices: use explicit Green.
for l,N in [(100,81),(150,201),(180,201)]:
    H0=9 # safely exceeds log_lambda(16N)+2 for these dimensions
    for k in range(0,(l-2*H0-4)//51+1):
        for _ in range(8):
            orders=[0]*(l+1)
            for z in range(k):orders[rng.randrange(1,l+1)]+=1
            w=[36*orders[i]+orders[i+1] for i in range(1,l)]
            # grow u for long arcs
            uu=[0,1]
            for i in range(2,l+1):uu.append(6*uu[-1]-uu[-2])
            J=[F(0)] + [sum(F(uu[min(i,j)]*uu[l-max(i,j)],uu[l])*w[j-1] for j in range(1,l))+F((N-1)*(uu[i]+uu[l-i]),uu[l]) for i in range(1,l)] + [F(0)]
            # all bad trimmed sites count ≤37k/3
            assert 3*sum(J[i]>=1 for i in range(H0,l-H0+1))<=37*k
            j=next(i+1 for i in range(H0,l-H0-2) if all(J[z]<1 for z in range(i,i+4)))
            assert orders[j+1]==0 and orders[j]==0 and orders[j+2]==0
            resets+=1
# 500 exponent margins using rational comparison.
assert F(73,50)*F(23,10)>3 # ln10 >2.3
assert F(73,10000)*F(23,10)>F(1,70)
assert F(2,1000)+F(13,80000)-F(998,25000)<-F(3,100)
assert F(4,1000)-F(1,70)<-F(1,200)
for m in range(1,16):
    A=powmat(((3,2),(4,3)),m)
    Fm=tuple(tuple(A[i][j]-int(i==j) for j in range(2)) for i in range(2))
    tr=A[0][0]+A[1][1]-2
    q=lambda x:x[0]**2-F(x[1]**2,2)
    for v in product(range(-5,6),repeat=2):
        assert q(mv(Fm,v))==-tr*q(v)
print("PASS: scalar guards;",nweyl,"Weyl cocycles;",reg,"register cases;",arcs,"Dirichlet/forced-arc identities;",resets,"reset envelopes; exact deck quadratic form.")
