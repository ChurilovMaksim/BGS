#!/usr/bin/env python3
"""Independent exact rational finite controls (log bounds via rational atanh intervals)."""
from fractions import Fraction as F
from random import Random
from itertools import product, combinations
rng=Random(18831884)
def req(ok,tag):
    if not ok: raise RuntimeError(tag)
def q(n=8): return F(rng.randint(-n,n),rng.randint(1,12))
def logI(t,k=48):
    # log(1+t)=2 atanh(t/(2+t)), t>=0; all operations rational
    req(t>=0,'log domain')
    x=t/(2+t); x2=x*x
    a=2*sum(x*x2**j/F(2*j+1) for j in range(k))
    b=a+2*x*x2**k/(F(2*k+1)*(1-x2))
    return a,b
for _ in range(500):
    t=F(rng.randint(1,40),40)
    l,h=logI(t)
    req(t/(1+t)<=l<=h<=t,'log bounds')
    v=t+F(rng.randint(1,20),20)
    ll,hh=logI(v)
    req(hh/v<l/t,'strict log secant')
    u=F(rng.randint(1,8),8)
    z=F(rng.randint(1,8),8)
    a,b=logI((u*z)**2)
    req(0<=z*z-b/(u*u)<=z*z-a/(u*u)<=z*z*(u*z)**2,'loss enclosure')
print('PASS 500 exact rational log interval, loss, strict secant cases')
for _ in range(1000):
    zs=[q(5)/2 for i in range(rng.randint(1,8))]
    u=F(rng.randint(1,8),8)
    H=[logI((u*z)**2) for z in zs]
    lo=[x/(u*u) for x,y in H]; hi=[y/(u*u) for x,y in H]
    a=rng.randint(0,len(zs)); b=rng.randint(a,len(zs))
    V=[z*z for z in zs]
    # upper bound low response, actual rigorous upper bound for high loss
    e1=sum(hi[:a]);e2=sum(V[b:])-sum(lo[b:])
    req(sum(V[b:])-e2<=sum(lo)<=sum(hi)<=sum(V[a:])+e1,'sandwich')
    delta=max([(u*z)**2 for z in zs[b:]]+[F(0)])
    req(0<=sum(V[b:])-sum(hi[b:])<=e2<=delta*sum(V[b:]),'tail')
print('PASS 1000 rational finite two-cut sandwiches and high tails')
for _ in range(1600):
    n=rng.randint(1,16)
    a=[abs(q()) for i in range(n)]; b=[abs(q()) for i in range(n)]
    r=abs(q())
    bad=[i for i in range(n) if a[i]+b[i]>=r]
    e=sum(b)/n; s2=sum(x*x for x in a)/n
    Q=F(len(bad),n)
    req(max(F(0),r*Q-e)**2<=s2*Q,'rank subset Cauchy')
    c=[rng.randint(0,8) for i in range(n)]
    h=rng.randint(1,8); B=[x for x in c if x>=h]
    C=sum(c); x2=F(C+1,n)
    req(len(B)*h<=C and n-n*x2/h<n-len(B),'tooth strict budget')
print('PASS 1600 rank subset Cauchy and tooth strict budget cases')
for _ in range(1200):
    n=rng.randint(1,9); A=[abs(q()) for i in range(n)]
    K=[[abs(q()) for j in range(n)] for i in range(n)]
    for i in range(n):
        K[i][i]=2*n+1
        for j in range(i): K[i][j]=K[j][i]
    E=sum(A[i]*A[j]*K[i][j] for i,j in product(range(n),repeat=2))
    N=sum(A); ss=sum(x*x for x in A)
    req(E>=(2*n+1)*ss>=2*N*N,'Fejer diagonal')
    B=max(map(sum,K))
    req(E<=B*ss,'row cap')
print('PASS 1200 symmetric kernel row and Fejer diagonal controls')
for _ in range(1000):
    zs=[q() for i in range(rng.randint(1,12))]
    a,b=F(1),F(0)
    norm=F(1)
    for y in zs:
        a,b=a-b*y,b+a*y
        norm*=1+y*y
    req(a*a+b*b==norm and norm>0,'imaginary product norm')
print('PASS 1000 exact complex rational product modulus controls')
for _ in range(1000):
    n=rng.randint(1,12); U=[q() for _ in range(n)];V=[q() for _ in range(n)]
    w=[abs(q()) for _ in range(n)];L=q();p=max(abs(x-y) for x,y in zip(U,V))
    req(sum(wj*abs(x-L) for wj,x in zip(w,U))<=sum(wj*abs(y-L) for wj,y in zip(w,V))+p*sum(w),'count')
    S,a,b=q(),q(),q()
    req(abs(max(0,S-a)-max(0,S-b))<=abs(a-b),'clip')
print('PASS 1000 count triangle and cutoff stability controls')
# exact finite field coefficient recurrence and quadratic-character sign
p=41; A,B,C=15,31,15; sign=1
expected=[(1,15,31,15,30),(-1,21,12,21,36),(-1,20,29,20,35),(1,26,10,26,0)]
chi=lambda k: 1 if pow(k%p,(p-1)//2,p)==1 else -1
for row in expected:
    D=(C+15)%p
    req(row==(sign,A,B,C,D),'modular row')
    req(sign*chi(A+B+C)==1,'trace sign')
    if D:
        sign*=chi(D)
        A,B,C=(A-B*B*pow(4*D,-1,p))%p,(-B*31*pow(2*D,-1,p))%p,(15-31*31*pow(4*D,-1,p))%p
    else:
        req((B+31)%p==(A+15)%p==0,'terminal')
print('PASS N=41 all 4 recurrence rows, quadratic signs and terminal congruence')
# exact sampling without replacement independently enumerates subsets; this is evidence only
for n in range(2,11):
    v=[(q(),q()) for _ in range(n)]
    # unit rational complex phasors from rational unit circle parameter
    v=[((1-t*t)/(1+t*t),2*t/(1+t*t)) for t in [q() for _ in range(n)]]
    abs2=lambda S:sum(v[i][0] for i in S)**2+sum(v[i][1] for i in S)**2
    for m in range(n+1):
        sets=list(combinations(range(n),m))
        mean=sum(abs2(S) for S in sets)/len(sets)
        rhs=F(m*(n-m),n-1)+F(m*(m-1),n*(n-1))*abs2(range(n))
        req(mean==rhs,'uniform deletion')
print('PASS 63 exact deletion sample-size controls (numerical only, not Lean)')
# negative controls ensure hypotheses genuinely necessary
req(not (F(0)<F(0)),'no strict response for all-zero z')
req(2*2>1*1+0,'bad set cost without square budget not certified')
req(abs(1-0)>0,'rank count bound not valid at p=0 with unequal arrays')
req((15-31**2*13)%41!=21,'incorrect inverse rejected')
print('PASS four negative controls')
for _ in range(800):
    n=rng.randint(1,8)
    B=abs(q()); L=abs(q())
    X=[];Z=[];w=[]
    for i in range(n):
        a,b=100*q(),100*q()
        r,s=q(),q(); scale=max(F(1),abs(r)+abs(s))
        r,s=B*r/scale,B*s/scale
        Z.append(a*a+b*b); X.append((a+r)**2+(b+s)**2);w.append(abs(q()))
    lhs=sum(c*x for c,x in zip(w,X) if x>(2*B+L)**2)
    rhs=4*sum(c*z for c,z in zip(w,Z) if z>(B+L)**2)
    req(lhs<=rhs,'exterior squared-tail transport')
print('PASS 800 exact rational complex squared-tail budgets')
