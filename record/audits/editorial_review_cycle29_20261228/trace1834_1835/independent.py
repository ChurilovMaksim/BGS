#!/usr/bin/env python3
"""Independent exact controls for the finite algebra in TRACE1834/1835.
No native spectral or asymptotic computation. All conditions fail closed under -O."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import gcd,isqrt
import json

C=Counter()
def req(x,msg):
    if not x: raise ArithmeticError(msg)
    C[msg]+=1
def zeros(n,m=None):return [[F(0) for _ in range(m or n)] for _ in range(n)]
def I(n):
    A=zeros(n)
    for i in range(n):A[i][i]=F(1)
    return A
def tr(A):return [list(row) for row in zip(*A)]
def add(A,B):return [[a+b for a,b in zip(u,v)] for u,v in zip(A,B)]
def sub(A,B):return [[a-b for a,b in zip(u,v)] for u,v in zip(A,B)]
def scale(A,t):return [[t*a for a in u] for u in A]
def mm(A,B):
    Bt=tr(B)
    return [[sum(a*b for a,b in zip(u,v)) for v in Bt] for u in A]
def mv(A,v):return [sum(a*b for a,b in zip(row,v)) for row in A]
def trace(A):return sum(row[i] for i,row in enumerate(A))
def dot(v,w):return sum(x*y for x,y in zip(v,w))
def va(v,w):return [a+b for a,b in zip(v,w)]
def vs(v,w):return [a-b for a,b in zip(v,w)]
def vc(a,v):return [a*b for b in v]
def diag(s):return [[F(x) if i==j else F(0) for j in range(len(s))] for i,x in enumerate(s)]
def rot(n,i,j,c=F(3,5),s=F(4,5)):
    A=I(n);A[i][i]=A[j][j]=c;A[i][j]=-s;A[j][i]=s
    return A
def realify(A):
    n=len(A)
    return [u+[F(0)]*n for u in A]+[[F(0)]*n+u for u in A]
def phase(n,c,s,r=F(1)):
    return [[r*c if i==j else -r*s if j==i+n else r*s if i==j+n else F(0)
             for j in range(2*n)] for i in range(2*n)]
def powers(A,T):
    P=[I(len(A))]
    for _ in range(T):P.append(mm(P[-1],A))
    return P
def norm2(A):return sum(x*x for row in A for x in row)

def inertia(A):
    """Congruence elimination over Q, exact zero pivots permitted."""
    A=[r[:] for r in A];pos=neg=zero=0
    while A:
        n=len(A)
        q=next((i for i in range(n) if A[i][i]),None)
        if q is None:
            ij=next(((i,j) for i in range(n) for j in range(i+1,n) if A[i][j]),None)
            if ij is None:zero+=n;break
            # replace e_i by e_i+e_j, giving nonzero diagonal pivot.
            i,j=ij
            for k in range(n):A[i][k]+=A[j][k]
            for k in range(n):A[k][i]+=A[k][j]
            q=i
        order=[q]+[i for i in range(n) if i!=q]
        A=[[A[i][j] for j in order] for i in order]
        a=A[0][0]
        if a>0:pos+=1
        else:neg+=1
        A=[[A[i][j]-A[i][0]*A[0][j]/a for j in range(1,n)] for i in range(1,n)]
    return pos,neg,zero
def count(A,Z,x):
    B=sub(A,Z);H=sub(mm(tr(B),B),scale(I(len(A)),x*x))
    p,n,k=inertia(H)
    req((n+k)%2==0,'complex doubled inertia parity')
    return (n+k)//2

Q=10**9
def sqrt_lo(x):return F(isqrt((x.numerator*Q*Q)//x.denominator),Q)
def sqrt_hi(x):
    y=sqrt_lo(x)
    return y if y*y==x else y+F(1,Q)
def atan_interval(x,t):
    y=sum(((-1)**j)*x**(2*j+1)/(2*j+1) for j in range(t))
    z=y+(-1)**t*x**(2*t+1)/(2*t+1)
    return min(y,z),max(y,z)
a,b=atan_interval(F(1,5),24);c,d=atan_interval(F(1,239),8)
pi0=16*a-4*d;pi1=16*b-4*c
# Compress exact interval endpoints outward to avoid enormous rational
# denominators during subsequent inertia computations. The intervals
# remain certified; the arithmetic never rounds inward.
ROUND_DEN=10**22
def down(x):return F((x*ROUND_DEN).__floor__(),ROUND_DEN)
def outward_up(x):return F((x*ROUND_DEN).__ceil__(),ROUND_DEN)
pi0=down(pi0);pi1=outward_up(pi1)
def sin_lo(x,k=7):
    term=x;y=F(0)
    for j in range(k):
        y+=term;term*=-x*x/((2*j+2)*(2*j+3))
    return min(y,y+term)
def sin_hi(x,k=7):
    term=x;y=F(0)
    for j in range(k):
        y+=term;term*=-x*x/((2*j+2)*(2*j+3))
    return max(y,y+term)
def edge_lo(T):return down(2*sin_lo(pi0/(4*T+2)))
def edge_hi(T):return outward_up(2*sin_hi(pi1/(4*T+2)))
phases=[(F(1),F(0)),(F(3,5),F(4,5)),(F(-5,13),F(12,13)),(F(0),F(-1))]
rs=[F(1,3),F(2,3),F(4,5)]

# Exact dense nonnormal contractions with rational square-root defect and
# genuinely complex phases, not the weighted-shift-only sample of old controls.
mag=[F(0),F(3,5),F(4,5),F(1),F(5,13)]
defect=[F(1),F(4,5),F(3,5),F(0),F(12,13)]
for n in (3,4):
    for seed in range(3):
        U=I(n);V=I(n)
        for j in range(n-1):
            U=mm(U,rot(n,j,j+1,F(3,5),F(4,5) if (j+seed)%2 else F(-4,5)))
            V=mm(V,rot(n,j,n-1,F(5,13),F(12,13) if (j+seed)%2 else F(-12,13)))
        sel=[(j+seed)%5 for j in range(n)]
        D=mm(mm(U,diag([mag[j] for j in sel])),tr(V))
        F0=mm(mm(V,diag([defect[j] for j in sel])),tr(V))
        req(mm(tr(F0),F0)==sub(I(n),mm(tr(D),D)),'exact explicit defect')
        req(mm(tr(D),D)!=mm(D,tr(D)),'actual nonnormal fixture')
        P=powers(D,7);A=realify(D);E=realify(F0);A_p=[realify(B) for B in P]
        for T in (1,2,3,5,7):
            O=[mm(E,A_p[j]) for j in range(T)]
            K=zeros(2*n)
            for Oj in O:K=add(K,mm(tr(Oj),Oj))
            req(K==sub(I(2*n),mm(tr(A_p[T]),A_p[T])),'dense energy identity')
            for (p,q) in phases:
                Z=phase(n,p,q)
                terminal=mm(E,A_p[T])
                for j,Oj in enumerate(O):
                    rhs=sub(O[j+1] if j+1<T else terminal,mm(Z,Oj))
                    req(mm(Oj,sub(A,Z))==rhs,'dense phase intertwining components')
                if T==2:
                    bad=sub(zeros(2*n),mm(Z,O[-1]))
                    if norm2(terminal)>0:
                        req(mm(O[-1],sub(A,Z))!=bad,'missing terminal negative')
                for r in rs:
                    Zr=phase(n,p,q,r);S=zeros(2*n);Zp=powers(Zr,T)
                    for j in range(T):S=add(S,mm(Zp[T-1-j],A_p[j]))
                    req(mm(sub(A,Zr),S)==sub(A_p[T],Zp[T]),'dense interior complex telescope')
                # Use independently computed rank-q approximation: keep q
                # columns with largest norms. Remaining Frobenius norm is a
                # rigorous upper bound, coded without any SVD.
                col=sorted([sum(P[T][i][j]**2 for i in range(n)) for j in range(n)],reverse=True)
                for qrank in range(n):
                    eps=sqrt_hi(sum(col[qrank:]))
                    if eps<1:
                        lo=edge_lo(T)*sqrt_lo(1-eps*eps)-eps
                        if lo>0:
                            x=F(9,10)*lo
                            req(count(A,Z,x)<=qrank,'exact edge rank upper')
                    for r in rs:
                        lo=(1-r)*(r**T-eps)
                        if lo>0:
                            x=F(9,10)*lo
                            req(count(A,phase(n,p,q,r),x)<=qrank,'exact interior rank upper')

# Exact projected trace extraction with a noncommuting positive covariance.
for n in range(2,8):
    for seed in range(5):
        R=I(n);S=I(n)
        for i in range(n-1):
            R=mm(R,rot(n,i,i+1,F(3,5),F(4,5)))
            S=mm(S,rot(n,i,n-1,F(5,13),F(12,13) if (i+seed)%2 else -F(12,13)))
        hs=[F(((i+seed)*7)%19,19) for i in range(n)]
        ws=[F(4+i,3+seed) for i in range(n)]
        H=mm(mm(R,diag(hs)),tr(R));Omega=mm(mm(S,diag(ws)),tr(S))
        req(mm(H,Omega)!=mm(Omega,H),'noncommuting covariance')
        loss=trace(mm(H,Omega));mass=trace(Omega);cap=max(ws)
        for delta2 in [F(1,4),F(1,2),F(3,4)]:
            flags=[x<=delta2 for x in hs]
            proj=mm(mm(R,diag(flags)),tr(R));m=trace(mm(proj,Omega))
            rhs=mass-loss/delta2
            req(m>=rhs,'spectral trace inequality')
            req(sum(flags)*cap>=m,'spectral rank extraction')
            if rhs>0:req(sum(flags)*cap>=rhs,'positive extracted rank')

# Exact delayed nonorthogonal tails with mixed-boundary plateau,
# arbitrary rational early weights and genuinely complex phases.
for T in range(2,6):
    for M in (4,5):
        n=T+M;D=zeros(n)
        for j in range(T):D[j+1][j]=F(1)
        D[T+1][T]=F(1,3);D[T+2][T]=F(1,4);D[T+2][T+1]=F(1,5)
        for j in range(T+2,n-1):D[j+1][j]=F(1,6)
        req(inertia(sub(I(n),mm(tr(D),D)))[1]==0,'delayed contraction')
        req(mm(tr(D),D)!=mm(D,tr(D)),'delayed nonnormal')
        A=realify(D);v=[F(1)]+[F(0)]*(2*n-1)
        orbit=[v]
        for j in range(n):orbit.append(mv(A,orbit[-1]))
        req(dot(orbit[T+1],orbit[T+2])!=0,'nonorthogonal late vectors')
        req(not any(orbit[n]),'delayed final actual exit')
        for q in range(2):
            u=[F((j+1)*(q+1),T*(q+1)+1) for j in range(T)]
            B=sum(x*x for x in u);E=sum((u[j]-(u[j-1] if j else 0))**2 for j in range(T))
            for p,s in phases:
                Z=phase(n,p,s);Zi=tr(Z)
                zpow=powers(Zi,n);w=[F(0)]*(2*n);wrong=w[:]
                for j in range(n):
                    vj=mv(zpow[j],orbit[j])
                    w=va(w,vc(u[min(j,T-1)],vj))
                    if j<T:wrong=va(wrong,vc(u[j],vj))
                req(dot(w,w)>=B,'plateau lower norm')
                loss=mv(sub(A,Z),w)
                req(dot(loss,loss)==E,'plateau exact early difference')
                bad=mv(sub(A,Z),wrong)
                req(dot(bad,bad)==E+u[-1]**2,'wrong termination adds terminal energy')
                for r in rs:
                    Zr=phase(n,p,s,r);Zp=powers(Zr,n);S=[F(0)]*(2*n)
                    for j in range(n):S=va(S,mv(Zp[n-1-j],orbit[j]))
                    req(dot(S,S)>=r**(2*(M-1)),'interior isolated final term')
                    l=mv(sub(A,Zr),S)
                    req(dot(l,l)==r**(2*n),'interior exact terminal residual')

# True strict upper/lower clock separation over exact rational y=pi/(2x),
# with noninteger y; independent directed rational trig intervals.
for k in range(14,101):
    for j in range(13):
        y=F(13*k+j,13)
        up=2*((y-2).__floor__()//2)
        low=(y+2).__ceil__()
        req(y-5<=up<=y-2 and y+2<=low<=y+4,'clock rounding ranges')
        xlo=pi0/(2*y);xhi=pi1/(2*y)
        req(edge_lo(up)-xhi>F(1,10*up*up),'strict upper inclusive-cut margin')
        req(xlo-edge_hi(low)>F(1,10*low*low),'strict lower inclusive-cut margin')
        bt=F(2*low+1,4)
        req(bt*(1-(edge_hi(low)/xlo)**2)>F(1,10),'nonzero projected trace mass at rounded clock')

# Independent exact finite kernel count on torus grids, covering recurrence
# count arithmetic but not estimating the actual physical conjugacy constants.
L=[[3,4],[2,3]];P=I(2)
for u in range(1,7):
    P=mm(P,L);A=sub(P,I(2));a,b=A[0];c,d=A[1]
    det=int(abs(a*d-b*c));g=gcd(gcd(abs(int(a)),abs(int(b))),gcd(abs(int(c)),abs(int(d))))
    req(det==int(P[0][0]+P[1][1]-2),'linear period determinant')
    for m in range(2,18):
        cnt=sum(1 for x,y in product(range(m),repeat=2) if (a*x+b*y)%m==0 and (c*x+d*y)%m==0)
        req(cnt==gcd(m,g)*gcd(m,det//g),'exact torus kernel Smith count')

print(json.dumps({'arithmetic':'exact Fraction, integer, directed alternating rational trigonometric brackets',
                  'native_tower_simulated':False,'counts':dict(C),'total':sum(C.values())},sort_keys=True))
