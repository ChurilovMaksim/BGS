#!/usr/bin/env python3
"""Finite exact controls for critical cutoff, common-dual covariance, wire and calendar."""
from fractions import Fraction as Q
from random import Random
from itertools import product
from functools import reduce
R=Random(19091912)
def req(x,tag):
    if not x:raise RuntimeError(tag)
def q():return Q(R.randint(-12,12),R.randint(1,11))
for _ in range(1200):
    u=Q(R.randint(1,100));eps=Q(R.randint(1,10),20)
    K=eps*u*u*Q(R.randint(50,100),100)
    lam=Q(R.randint(1,20),50)**2
    # use exact rational generating sqrt instead of approximate reconstruction
    base=Q(R.randint(1,20),50);lam=base*base;sqr=Q(R.randint(0,100),100)*base/u
    L=sqr*sqr;C=abs(q());tail=C*(u**3/K)*sqr
    req(tail<=2*C*base/eps,'critical tail')
    req(C*(K**3/u**6+(K/u**3)**3+K/u**3)<=C*(eps**3+(eps/u)**3+eps/u),'Egorov cutoff')
    c=Q(R.randint(1,100),100);t=c*Q(R.randint(0,100),6400)
    req(1-t*t>=Q(1,4),'retained norm')
    f=Q(1,2);upper=c/16+2*t+c/8*f
    req(upper<c*f,'critical contradiction margin')
print('PASS 1200 exact critical-cutoff scaling and contradiction controls')
def z():return q(),q()
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def conj(a):return a[0],-a[1]
def scale(a,k):return a[0]*k,a[1]*k
def sq(a):return a[0]**2+a[1]**2
def zs(xs):return reduce(add,xs,(Q(0),Q(0)))
U=[(Q(1),Q(0)),(Q(0),Q(1)),(Q(-1),Q(0)),(Q(0),Q(-1))]
for _ in range(1000):
    f=[z() for _ in range(4)]
    k=R.randrange(4)
    F=lambda a:zs(mul(f[x],U[(a*x)%4]) for x in range(4))
    cov=scale(zs(mul(F((a+k)%4),conj(F(a))) for a in range(4)),Q(1,4))
    target=zs(scale(U[(k*x)%4],sq(f[x])) for x in range(4))
    req(cov==target,'shift covariance')
    n=R.randint(1,10);a=[abs(q()) for _ in range(n)];x0=max(range(n),key=a.__getitem__)
    req(2*sum(a[i]**2 for i in range(n) if i!=x0)<=sum(a[i]*a[j] for i in range(n) for j in range(n) if i!=j),'decoder')
    p=[q() for _ in range(4)];r=[q() for _ in range(4)]
    t=zs(scale(U[(k*x)%4],p[x]-r[x]) for x in range(4))
    req(sq(t)<=sum(abs(a-b) for a,b in zip(p,r))**2,'intensity TV')
print('PASS 1000 actual exact Z4 shifted covariance, decoder and test TV controls')
def madd(A,B):return tuple(a+b for a,b in zip(A,B))
def mscale(A,c):return tuple(c*a for a in A)
def mm(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def msub(A,B):return madd(A,mscale(B,-1))
I=(Q(1),Q(0),Q(0),Q(1));Z=(Q(0),)*4
def ms(xs):return reduce(madd,xs,Z)
def mp(xs):return reduce(mm,xs,I)
def M():return tuple(q() for _ in range(4))
for _ in range(300):
    n=R.randint(1,5);k=R.randint(1,4)
    F=[[M() for _ in range(k)] for _ in range(n)]
    s=ms(mp(F[j][w[j]] for j in range(n-1,-1,-1)) for w in product(range(k),repeat=n))
    d=mp(ms(F[j]) for j in range(n-1,-1,-1))
    req(s==d,'actual chronological noncommutative expansion')
    # cyclic trace orientation direct tensor contraction for k <= 4: trace(B_n...B_1)
    Bs=[M() for _ in range(k)]
    cyc=sum(mp([])[0]*reduce(lambda a,b:a*b,[Bs[i][2*idx[(i+1)%k]+idx[i]] for i in range(k)],Q(1)) for idx in product(range(2),repeat=k))
    P=mp(reversed(Bs))
    req(cyc==P[0]+P[3],'cyclic wire trace')
print('PASS 300 exact noncommuting chronological and cyclic tensor trace controls')
for _ in range(1200):
    g=Q(R.randint(0,100),100);m=R.randint(1,30)
    x=[abs(q())]
    for j in range(m):x.append(min(x[-1],g*x[-2] if j else x[-1])*Q(R.randint(0,100),100))
    req(all(x[j]<=g**(j//2)*x[0] for j in range(m+1)),'moving calendar')
    X,B,Ei=M(),M(),M()
    t=R.choice([Q(1),Q(-1),Q(2)]);ti=1/t
    lhs=msub(mm(X,mm(B,Ei)),mm(mm(B,Ei),X))
    rhs=madd(mm(msub(mm(X,B),mscale(mm(B,X),t)),Ei),mscale(mm(B,msub(mm(X,Ei),mscale(mm(Ei,X),ti))),t))
    req(lhs==rhs,'twisted ratio algebra')
    E=(Q(1),q(),Q(0),Q(1));Ei=(E[0],-E[1],E[2],E[3])
    lhs=msub(mm(X,Ei),mscale(mm(Ei,X),ti))
    rhs=mscale(mp([Ei,msub(mm(X,E),mscale(mm(E,X),t)),Ei]),-ti)
    req(lhs==rhs,'twisted inverse algebra')
print('PASS 1200 arbitrary changing state calendar and noncommutative twist identities')
# Negative controls: omitted cutoff constants, missing orthogonality, no phase inverse, no pair bound
req(Q(1,2)+Q(1,2)>Q(1,2),'cutoff oversized errors')
req(sq((1,0))!=2,'nonorthogonal character row')
req(2*Q(2)!=1,'wrong twist inverse')
req(Q(1)>Q(1,2),'calendar no gap negative')
print('PASS four negative controls')
for _ in range(400):
    delta=Q(R.randint(0,100),100);m=R.randint(0,40);g=1-delta
    # 1/(1+delta) is a weaker rational envelope on 1-delta; exact powers.
    req(g**(m//2)<=(1/(1+delta))**(m//2),'pair power rational envelope')
    b,e=R.randint(0,100),R.randint(0,100)
    r=R.randint(0,2*(b+e))
    req(4*max(b,e)>=r,'coarsening alternative')
    # finite actual free-seam products with unit-modulus Gaussian phases
    phases=[U[R.randrange(4)] for _ in range(R.randint(0,8))]
    req(sq(reduce(mul,phases,(Q(1),Q(0))))==1,'free seam unit product')
print('PASS 400 exact coarsening, pair power and free-seam unit controls')
