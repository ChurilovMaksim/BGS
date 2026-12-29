#!/usr/bin/env python3
"""Independent exact finite controls for TRACE1845--1848.
Prior independent matrix primitives; new cyclotomic frame, entropy, Abel,
Cauchy-Schur, modular order and harmonic interval checks. No native tower
simulation or asymptotic upper bound. Fail closed even under -O.
"""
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
from functools import lru_cache
from math import gcd,lcm,ceil
from itertools import product
import sympy as sp

# Exact directed rational logarithms and exponentials for finite entropy and
# harmonic controls. All decisions use Fraction, not a decimal float.
@lru_cache(None)
def log_unit(t):
    if not F(1)<=t<=2:raise ArithmeticError('log-reduced argument')
    z=(t-1)/(t+1);p=z;su=F(0);n=50
    for j in range(n):su+=2*p/(2*j+1);p*=z*z
    return su,su+2*p/((2*n+1)*(1-z*z))
LOG2=log_unit(F(2))
@lru_cache(None)
def logbr(t):
    t=F(t)
    if t<=0:raise ArithmeticError('log domain')
    k=0
    while t<1:t*=2;k-=1
    while t>=2:t/=2;k+=1
    a,b=log_unit(t)
    if k>=0:return k*LOG2[0]+a,k*LOG2[1]+b
    return k*LOG2[1]+a,k*LOG2[0]+b
@lru_cache(None)
def expbr(t):
    t=F(t)
    if t<0:
        a,b=expbr(-t);return 1/b,1/a
    if t>8:raise ArithmeticError('exp test range')
    s=F(1);p=F(1)
    for k in range(1,81):p*=t/k;s+=p
    return s,s+p*t/81/(1-t/82)

# Exact ordinary Weyl frame in Q[z]/Phi_{2N}; evaluate the full grid sum,
# including physical-frequency alias signs, with integer polynomial coefficients.
# All tested matrix entries compare coefficients, not floating complex values.
X=sp.Symbol('X')
for N in (3,5,7,9,11):
    poly=sp.Poly(sp.cyclotomic_poly(2*N,X),X)
    deg=poly.degree()
    rem=[]
    for j in range(2*N):
        P=sp.rem(sp.Poly(X**j,X),poly)
        rem.append(tuple(int(P.nth(k)) for k in range(deg)))
    def polyadd(p,expo,c):
        if c:
            v=rem[expo%(2*N)]
            for j in range(deg):p[j]+=c*v[j]
    L=isqrt(N);u=[max(L-abs((y+N//2)%N-N//2),0) for y in range(N)];B=sum(v*v for v in u)
    req(B==(2*L**3+L)//3,'exact tent norm')
    req(sum((u[(i+1)%N]-u[i])**2 for i in range(N))==2*L,'exact tent translated difference')
    for k,l in [(0,0),(1,0),(0,1),(3,-2),(N+1,-2),(N,N+1),(-N,2*N+1)]:
      for y,yp in product(range(N),repeat=2):
        actual=[0]*deg;pred=[0]*deg
        # N*B times the actual frame operator; evaluate full finite sum.
        for a in range(N):
            coeff=u[(y-a)%N]*u[(yp-a)%N]
            if coeff:
                for d in range(N):polyadd(actual,2*k*a+2*d*(l+y-yp),coeff)
        if (yp-y-l)%N==0:
            # N*B times conjugate ordinary Weyl expectation * W(y,y').
            # The two signed midpoint factors cancel only with same lift.
            for t in range(N):polyadd(pred,-k*l-2*k*t+k*l+2*k*y,N*u[t]*u[(t+l)%N])
        req(actual==pred,'exact cyclotomic ordinary and aliased frame covariance')
        if k==l==0:req(actual==([N*B]+[0]*(deg-1) if y==yp else [0]*deg),'exact tight frame entry')
    # Exact computational-basis frame probabilities and scalar Jensen in C.
    z=[(F((a+d)%5-2,3),F((2*a-d)%7-3,4)) for a in range(N) for d in range(N)]
    probs=[[F(u[(y-a)%N]**2,N*B) for a in range(N) for d in range(N)] for y in range(N)]
    for row in probs:req(sum(row)==1,'exact frame conditional probability')
    for i in range(N*N):req(sum(row[i] for row in probs)==F(1,N),'exact uniform averaged grid probability')
    tt=F(1,3)
    for row in probs:
        m=[sum(p*v[j] for p,v in zip(row,z)) for j in (0,1)]
        sq_m=sum(x*x for x in m);sq_z=sum(p*(a*a+b*b) for p,(a,b) in zip(row,z))
        req(sq_m<=sq_z,'exact complex norm-square Jensen')
        lhs=expbr(tt*sq_m)[1]
        rhs=sum(p*expbr(tt*(a*a+b*b))[0] for p,(a,b) in zip(row,z))
        req(lhs<=rhs,'directed scalar exponential Jensen')

# Deterministic entropy convolution/Young controls, emphatically finite
# algebraic implications, not a native Gibbs tail demonstration.
for n in (6,9,16,24):
 for k in (1,n//2,n):
    ns=[k]+[1]*(n-k)+[0]*(k-1)
    q=[F(1,1+min(h,n-h)**2) for h in range(n)];Q=sum(q)
    req(F(1)<=Q<5,'exact bounded bin kernel row mass')
    L=[sum(q[h]*ns[(s-h)%n] for h in range(n)) for s in range(n)]
    for s,h in product(range(n),repeat=2):
      a,b=ns[s],ns[(s-h)%n]
      # Entropy pair majorant follows choosing larger count; verify the
      # integer factors, then use monotonicity of log(2+x).
      req(a*b<=max(a,b)**2,'exact entropy pair product majorant')
    lhs=sum(ns[s]*L[s]*logbr(2+L[s])[1] for s in range(n))
    rhs=6*Q*Q*sum(a*a*logbr(F(2+a))[0] for a in ns)
    req(lhs<=rhs,'directed entropy convolution bound')
for x in [F(1,2),F(1),F(3,2),F(3),F(8),F(21)]:
 for y in (F(0),F(1,4),F(1),F(2),F(3)):
    if x==1 and y==0:req(x*y==0,'Young exact equality');continue
    rhs=x*logbr(x)[0]-x+expbr(y)[0]
    req(x*y<=rhs,'directed scalar Young entropy inequality')

# Gaussian rationals for independent exact Cauchy determinant and window checks.
G0=(F(0),F(0));G1=(F(1),F(0))
def ca(a,b):return a[0]+b[0],a[1]+b[1]
def cs(a,b):return a[0]-b[0],a[1]-b[1]
def cm(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def cv(t,a):return t*a[0],t*a[1]
def cb(a):return a[0],-a[1]
def cabs(a):return a[0]**2+a[1]**2
def cd(a,b):return cv(1/cabs(b),cm(a,cb(b)))
def csum(v):
    a=G0
    for b in v:a=ca(a,b)
    return a
def cp(a,k):
    if k<0:return cp(cb(a),-k) # only unit complex arguments
    o=G1
    while k:
        if k%2:o=cm(o,a)
        a=cm(a,a);k//=2
    return o
def unit(t):return (1-t*t)/(1+t*t),2*t/(1+t*t)
def realC(A):
    return [[x[0] for x in r]+[-x[1] for x in r] for r in A]+[[x[1] for x in r]+[x[0] for x in r] for r in A]
def det(A):
    A=[[F(x) for x in row] for row in A];n=len(A);ans=F(1)
    for j in range(n):
        k=next((k for k in range(j,n) if A[k][j]),None)
        if k is None:return F(0)
        if k!=j:A[k],A[j]=A[j],A[k];ans=-ans
        v=A[j][j];ans*=v
        for k in range(j+1,n):
            c=A[k][j]/v
            A[k]=[x-c*y for x,y in zip(A[k],A[j])]
    return ans
def inv(A):
    A=[[F(x) for x in row]+r for row,r in zip(A,I(len(A)))];n=len(A)
    for j in range(n):
        k=next((k for k in range(j,n) if A[k][j]),None)
        if k is None:raise ArithmeticError('singular')
        A[j],A[k]=A[k],A[j];v=A[j][j];A[j]=[x/v for x in A[j]]
        for k in range(n):
            if k!=j:
                c=A[k][j];A[k]=[x-c*y for x,y in zip(A[k],A[j])]
    return [r[n:] for r in A]
def cauchy(pts,s):
    return [[cd(G1,cs(G1,cv(s,cm(a,cb(b))))) for b in pts] for a in pts]
def massgram(G,w):
    e=csum(cv(w[i]*w[j],G[i][j]) for i in range(len(w)) for j in range(len(w)))
    req(e[1]==0,'exact Gram energy real')
    return e[0]
for q in range(1,7):
 for seed in range(3):
    pts=[unit(F(2*j-q+seed, q+3)) for j in range(q)]
    req(len(set(pts))==q,'exact distinct Gaussian support')
    weights=[F((j+2)*3,seed+3+j) for j in range(q)];N=sum(weights)
    for s in (F(1,4),F(3,5),F(19,20)):
        G=cauchy(pts,s);A=realC(G);GG=realC([[cs(x,G1) for x in row] for row in G])
        req(inertia(A)==(2*q,0,0),'exact positive Cauchy Gram')
        # complex determinants squared under realification.
        req(det(GG)==s**(2*q)*det(A),'exact rank-one Cauchy determinant ratio')
        ones=[F(1)]*q+[F(0)]*q
        req(dot(ones,mv(inv(A),ones))==1-s**q,'exact inverse Cauchy scalar')
        E=massgram(G,weights)
        req(E*(1-s**q)>=N*N,'exact weighted Cauchy lower derivative')

# Exact upper derivative in zero-prefix cases, strict vs equality and weighted
# support-cardinality negative. Complex phases from rational unit conjugations.
P4=[G1,(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))]
for rotc in [unit(F(1,2)),unit(F(3,7)),G1]:
  fixtures=[([cm(rotc,P4[0])],[F(1,3)],1,True),
            ([cm(rotc,P4[i]) for i in (0,2)],[F(2,7),F(2,7)],2,True),
            ([cm(rotc,u) for u in P4],[F(1,3)]*4,4,True),
            ([cm(rotc,u) for u in P4],[F(2,7),F(3,8),F(2,7),F(3,8)],2,False)]
  # Union of two different rotated antipodal clocks, positive real masses.
  a=unit(F(2,3));b=unit(F(1,5));fixtures.append(([a,cv(-1,a),b,cv(-1,b)],[F(1,5),F(1,5),F(2,5),F(2,5)],2,False))
  for pts,w,K,eq in fixtures:
    N=sum(w)
    for m in range(1,K):req(csum(cv(t,cp(z,m)) for z,t in zip(pts,w))==G0,'exact zero harmonic prefix')
    for r in (F(1,4),F(2,3),F(9,10)):
        E=massgram(cauchy(pts,r),w)
        req(E*(1-r**K)<=N*N,'exact Schur upper derivative')
        req((E*(1-r**K)==N*N)==eq,'exact clock equality vs strict case')
        if K==2 and N<1:req(E < N*N/(1-r) if eq else True,'negative q>N lower floor generalization')
# Exact all-carrier Fejer modulation identity, with rational unit points.
for q in (2,3,4,5):
    pts=[unit(F(2*j-q,q+1)) for j in range(q)]
    for K in (1,2,5):
      for M in (-11,-3,0,4,12):
        b=M+K//2;L=2*K
        def p(m):return csum(cp(z,m) for z in pts)
        window=sum((1-F(abs(m-b),L))*cabs(p(m)) for m in range(b-L+1,b+L))
        pair=G0
        for a,c in product(pts,repeat=2):
            z=cm(a,cb(c));ker=cabs(csum(cp(z,l) for l in range(L)))/L
            pair=ca(pair,cv(ker,cp(z,b)))
        req(pair==(window,F(0)),'exact modulated window pair identity')
        req(sum(cabs(p(m)) for m in range(M,M+K))<=2*window,'exact arbitrary carrier block majorant')
# Exact simple zero-prefix comparator placements, prefix certificate by complete
# clock sizes and rational near-common rotations; no angular float decisions.
for N in range(2,55):
  for K in range(1,N+1):
    q,s=divmod(N,K);sizes=[K]*(q-1)+[K+s] if q>=2 else [N]
    angles=[(F(j,d)+F(i+1,100*N**3))%1 for i,d in enumerate(sizes) for j in range(d)]
    req(len(angles)==len(set(angles))==N,'exact distinct rotated clock geometry')
    req(all(d>=K for d in sizes),'exact complete-clock zero prefix')
    if q>=2:
      for j in range(1,q+1):
        mass=sum(d for d in sizes if j*K%d==0)
        req(3*mass>=N,'exact positive multiple carrier component mass')
      req(max(F(i+1,100*N**3)*N for i in range(len(sizes)))<F(1,100),'exact common phase angular margin')
# Exact modular Hensel sqrt(2), order of lambda through n=25, counts and finite
# root bounds. No diagonalization at coupling beyond machine precision.
a=17;mod=41
for n in range(1,26):
    if n>1:
        a=next(a+j*mod for j in range(41) if ((a+j*mod)**2-2)%(mod*41)==0);mod*=41
    la=(3+2*a)%mod;N=mod;ell=5*41**(n-1)
    req(a*a%N==2 and pow(la,ell,N)==1,'exact Hensel eigenvalue order upper')
    if n==1:req(pow(la,1,N)!=1,'exact base order five')
    else:req(pow(la,ell//41,N)!=1,'exact Hensel order not smaller')
    req(1+8*sum(5*41**(s-1) for s in range(1,n+1))==N,'exact bare cycle total cardinality')
    req(1+sum(F(41**(2*s)-41**(2*s-2),5*41**(s-1)) for s in range(1,n+1))==1+F(42,5)*(N-1)<9*N,'exact bare multiplicity square identity')
    delta=F(117*N*N,100*10**80)
    if n<=24:
       req(delta<F(3033,10**6),'exact finite phase displacement n<=24')
       req((F(3506,1000)-F(245,100)*delta)**2>F(122,10) and (F(3742,1000)+F(245,100)*delta)**2<F(141,10),'exact literal finite root budget n<=24')
    else:
       req(delta<F(5098,1000),'exact finite phase displacement n=25')
       req((F(3742,1000)+F(245,100)*delta)**2<264,'exact literal finite root budget n=25')
       req(delta<6,'exact same-tooth bin margin at last level (2pi>6)')
req(F(3506,1000)**2<F(504,41) and F(3742,1000)**2>14 and F(245,100)**2>6,'exact rational square root guards')
req(logbr(F(41))[1]<F(38,10) and logbr(F(41,20))[1]<F(8,10),'directed elementary logarithm bounds')
# Exact direct small-level trace prefix vs harmonic formula.
for n in (1,2):
    N=41**n;M=(N-1)//4
    direct=sum(F(1+sum(41**(2*s)-41**(2*s-2) for s in range(1,n+1) if m%(5*41**(s-1))==0),m*N) for m in range(1,M+1))
    harm0=lambda t:sum((F(1,j) for j in range(1,t+1)),F(0))
    harmonic=harm0(M)/N+F(336,41)*sum(harm0((41**(u+1)-1)//20)/41**u for u in range(n))
    req(direct==harmonic,'exact direct bare prefix harmonic identity')
    req(F(504,41)<direct<14,'exact finite bare crude bounds')
# Independent harmonic interval: trapezoidal (not midpoint) quadrature
# surplus bounded by sup f'' /12 per unit interval for f=1/x;
# sum <= 1/(12M^2)+1/(6M^3). Directed 10^50 fixed-point prefix.
CUT=100000;SCALE=10**50;H=[0]
for j in range(1,CUT+1):H.append(H[-1]+SCALE//j)
def harmbr(t):
    if t<=CUT:return F(H[t],SCALE),F(H[t]+t,SCALE)
    lo,hi=logbr(F(t,CUT));base=F(1,2*t)-F(1,2*CUT)
    err=F(1,12*CUT**2)+F(1,6*CUT**3)
    return F(H[CUT],SCALE)+lo+base,F(H[CUT]+CUT,SCALE)+hi+base+err
lo=hi=F(0);U=17
for u in range(U):
    t=(41**(u+1)-1)//20;a,b=harmbr(t);lo+=a/41**u;hi+=b/41**u
# Exact affine tail of 1.8+4u, derived by summing geometric series from U.
hi+=F(1,41**U)*((F(9,5)+4*U)*F(41,40)+4*F(41,1600))
lo*=F(336,41);hi*=F(336,41)
req(F('13.33893059909153')<lo<=hi<F('13.33893059909156'),'independent trapezoidal enclosure bare limiting constant')
req(hi-lo<F(1,10**14),'directed bare limiting width <1e-14')
print(json.dumps({'arithmetic':'exact Fraction, cyclotomic polynomial reduction, Gaussian-rational Gram determinants/inverses, directed rational log/exp and trapezoidal harmonic enclosure',
                  'counts':dict(C),'total':sum(C.values()),'native_tower_simulated':False,
                  'bare_constant_enclosure':['13.33893059909153','13.33893059909156']},sort_keys=True))
