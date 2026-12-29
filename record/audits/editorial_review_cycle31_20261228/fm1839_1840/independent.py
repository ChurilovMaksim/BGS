#!/usr/bin/env python3
"""Independent exact controls for TRACE1839/1840 and Li--Sze deletion.
Matrix primitives from the prior cycle's independent verifier; all tests
here are new and exact rational, no native tower simulation. Fail closed -O.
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
from functools import cmp_to_key
from math import lcm
R=10**22
def down(x):return F((x*R).__floor__(),R)
def up(x):return F((x*R).__ceil__(),R)
def sqrt_hi(x):
    y=F(isqrt((x.numerator*R*R)//x.denominator),R)
    return y if y*y==x else y+F(1,R)
def atan_interval(x,t):
    y=sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(t))
    z=y+(-1)**t*x**(2*t+1)/(2*t+1)
    return min(y,z),max(y,z)
a,b=atan_interval(F(1,5),24);c,d=atan_interval(F(1,239),8)
pi0=down(16*a-4*d);pi1=up(16*b-4*c)
def cos_interval(x,t=12):
    term=F(1);ss=F(0)
    for j in range(t):ss+=term;term*=-x*x/((2*j+1)*(2*j+2))
    return min(ss,ss+term),max(ss,ss+term)
def sin_interval(x,t=12):
    term=x;ss=F(0)
    for j in range(t):ss+=term;term*=-x*x/((2*j+2)*(2*j+3))
    return min(ss,ss+term),max(ss,ss+term)
def hbracket(m):
    lo=cos_interval(pi1/(m+1))[0];hi=cos_interval(pi0/(m+1))[1]
    return down(lo),up(hi)
def sin_weight(j,m):
    x=F(j+1,m+1) # reflect into half interval where sin monotone
    if 2*x>1:x=1-x
    if 2*x==1:return F(1)
    lo=sin_interval(pi0*x)[0];hi=sin_interval(pi1*x)[1]
    # rational midpoint; discrepancy far below any selected eta
    return F(int((lo+hi)*10**12/2),10**12)
def rectangular_realify(A):
    k=len(A[0])
    return [u+[F(0)]*k for u in A]+[[F(0)]*k+u for u in A]
def select(A,rows,cols):return [[A[i][j] for j in cols] for i in rows]
def rank(A):
    A=[[F(x) for x in r] for r in A];n=len(A);m=len(A[0]) if n else 0;k=0
    for j in range(m):
        q=next((i for i in range(k,n) if A[i][j]),None)
        if q is None:continue
        A[q],A[k]=A[k],A[q];u=A[k][j]
        for i in range(k+1,n):
            c=A[i][j]/u
            if c:A[i]=[a-c*b for a,b in zip(A[i],A[k])]
        k+=1
        if k==n:break
    return k
def H(A,Z):return scale(add(mm(tr(Z),A),mm(tr(A),Z)),F(1,2))
def ncount(Hh,y,strict=False):
    p,n,k=inertia(sub(Hh,scale(I(len(Hh)),y)))
    req(p%2==0 and k%2==0,'complex doubled inertia parity')
    return (p+(0 if strict else k))//2
phases=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]

# Exact dense nonnormal observation identities, all rank upper bounds
# with independent column-retention/Frobenius approximants and exact inertia.
mag=[F(0),F(3,5),F(4,5),F(1),F(5,13)]
defect=[F(1),F(4,5),F(3,5),F(0),F(12,13)]
for n in (3,4):
  for seed in range(3):
    U=I(n);V=I(n)
    for j in range(n-1):
      U=mm(U,rot(n,j,j+1,F(3,5),F(4,5) if (j+seed)%2 else -F(4,5)))
      V=mm(V,rot(n,j,n-1,F(5,13),F(12,13) if (j+seed)%2 else -F(12,13)))
    ids=[(j+seed)%5 for j in range(n)]
    D=mm(mm(U,diag([mag[j] for j in ids])),tr(V))
    E=mm(mm(V,diag([defect[j] for j in ids])),tr(V))
    req(mm(tr(E),E)==sub(I(n),mm(tr(D),D)),'exact defect for dense contraction')
    req(mm(tr(D),D)!=mm(D,tr(D)),'actual nonnormal fixture')
    P=powers(D,7);A=realify(D)
    for m in (1,2,3,5):
      O=[mm(E,P[j]) for j in range(m)];G=zeros(n)
      for Oj in O:G=add(G,mm(tr(Oj),Oj))
      req(G==sub(I(n),mm(tr(P[m]),P[m])),'exact observation Gram')
      B=zeros(n)
      for Oj in O:B=add(B,mm(tr(Oj),mm(Oj,D)))
      req(add(B,mm(tr(P[m]),P[m+1]))==D,'exact bilinear observation terminal')
      for j,Oj in enumerate(O):
        req(mm(Oj,D)==(O[j+1] if j+1<m else mm(E,P[m])),'exact observation intertwining')
      col=sorted([sum(P[m][i][j]**2 for i in range(n)) for j in range(n)],reverse=True)
      hm_hi=hbracket(m)[1]
      for q in range(n):
        eps=sqrt_hi(sum(col[q:]));y=hm_hi+eps+eps*eps+F(1,10**18)
        if y>=1:continue
        for c,s in phases:
          req(ncount(H(A,phase(n,c,s)),y)<=q,'exact nontrivial directional rank upper')
# Exact directional gap brackets for finite Dirichlet clocks.
for m in range(2,257):
    lo,hi=hbracket(m);nlo,nhi=hbracket(m+1)
    req((nlo-hi)*m**3>F(1) and (nhi-lo)*m**3<11,'directed adjacent Dirichlet gap')

# Directed finite scaling control, not an asymptotic proof. Invert the
# exterior Dirichlet threshold using theta=2 arctan sqrt((1-y)/(1+y)).
def sqrt_lo(x):return F(isqrt((x.numerator*R*R)//x.denominator),R)
for L in (20,37,100,257,1024,8192):
  for b in (1,2,5,12,30):
    y=1-F(b,L*L);t=(1-y)/(1+y)
    al,ah=atan_interval(sqrt_lo(t),20)[0],atan_interval(sqrt_hi(t),20)[1]
    lo=pi0/(2*ah)-1;hi=pi1/(2*al)-1
    req(lo.__floor__()==hi.__floor__(),'directed moving Hermitian clock integer')
    q=lo.__floor__()
    req(hbracket(q)[1]<=y<=hbracket(q+1)[0],'certified flanking Hermitian thresholds')
    leadinglo=pi0*L/sqrt_hi(F(2*b))-1
    leadinghi=pi1*L/sqrt_lo(F(2*b))-1
    req(max(abs(lo-leadinghi),abs(hi-leadinglo))<2*sqrt_lo(F(b))/L,'directed bounded Hermitian clock residual')

# Colored lower transfer on a genuine linear subspace, without using float
# Gram norms or eigensolvers. Rational tapered coefficients with very small
# interval-certified error; all inequalities verified by exact inertia.
for m in (2,3,4):
  k=2;n=k*(m+1);D0=zeros(n)
  for b in range(k):
    for j in range(m):D0[b*(m+1)+j+1][b*(m+1)+j]=F(1)
  X=[[F(int(i==b*(m+1))) for b in range(k)] for i in range(n)]
  U=I(n)
  for j in range(n-1):U=mm(U,rot(n,j,j+1,F(3,5),F(4,5)))
  for delta in (F(0),F(1,1000000)):
    D=add(scale(D0,1-delta),scale(U,delta));P=powers(D,m)
    req(inertia(sub(I(n),mm(tr(D),D)))[1]==0,'exact mixed contraction')
    W=[mm(A,X) for A in P];eta=10*m*delta
    if not eta:eta=F(1,10**10) # rational taper error absorbed
    for p in range(m):
      for j in range(m+1):
        err=sub(mm(tr(W[p]),W[j]),I(k) if p==j else zeros(k))
        req(norm2(err)<=eta**2,'uniform early/late full-block bound')
    A=realify(D);hlo,hhi=hbracket(m)
    for c,s in phases:
      Z=phase(n,c,s);Zp=powers(tr(Z),m)
      Wsum=zeros(2*n,2*k)
      for j in range(m):
        Wsum=add(Wsum,scale(mm(Zp[j],rectangular_realify(W[j])),sin_weight(j,m)))
      G=mm(tr(Wsum),Wsum);Qh=mm(mm(tr(Wsum),H(A,Z)),Wsum)
      req(inertia(G)==(2*k,0,0),'exact subspace injectivity')
      req(inertia(sub(Qh,scale(G,hlo-8*m*eta)))[1]==0,'exact Dirichlet uniform lower Rayleigh bound')
      req(inertia(sub(scale(G,hhi+8*m*eta),Qh))[1]==0,'exact Dirichlet uniform upper Rayleigh bound')
  # Missing terminal guard false: signed cycle returns with phase -1.
  cyc=zeros(m)
  for j in range(m-1):cyc[j+1][j]=1
  cyc[0][-1]=-1
  req(ncount(H(realify(cyc),phase(m,F(1),F(0))),hlo)==0,'negative unprotected final-date cycle')
  v=[F(0)]*(2*m)
  for j in range(m):v[j if j%2==0 else m+j]=(-1)**(j//2)*sin_weight(j,m)
  A=zeros(m)
  for j in range(m-1):A[j+1][j]=1
  q=dot(v,mv(H(realify(A),phase(m,F(0),F(1))),v))/dot(v,v)
  req(q< -hlo+F(1,10**9),'negative reversed phase')

# Exact all-phase minimum for diagonal complex matrices. The sign of each
# shifted directional coordinate is constant between finitely many normals;
# evaluate both boundary rays (inclusive) and each open arc using rational
# directions. No angular sampling approximation.
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def dd(a,b):return a[0]*b[0]+a[1]*b[1]
def polarhalf(a):return 0 if a[1]>0 or (a[1]==0 and a[0]>0) else 1
def cmp(a,b):
    if polarhalf(a)!=polarhalf(b):return polarhalf(a)-polarhalf(b)
    cr=cross(a,b);return -1 if cr>0 else 1 if cr<0 else 0
def normal(a,b):
    d=lcm(a.denominator,b.denominator);x=int(a*d);y=int(b*d);g=gcd(abs(x),abs(y));return F(x//g),F(y//g)
def mink(points,w):
    pts=[(x-w[0],y-w[1]) for x,y in points]
    rays=set()
    for a,b in pts:
      if a or b:
        u=normal(-b,a);rays.update([u,(-u[0],-u[1])])
    if not rays:rays={(F(1),F(0)),(F(-1),F(0))}
    seq=sorted(rays,key=cmp_to_key(cmp))
    dirs=seq[:]
    for i,u in enumerate(seq):
      v=seq[(i+1)%len(seq)];z=(u[0]+v[0],u[1]+v[1])
      if not any(z):z=(-u[1],u[0])
      dirs.append(z)
    # count nonnegative shifted values, including all zero eigenvectors.
    return min((sum(dd(u,v)>=0 for v in pts),u) for u in dirs)
for points in [
[(F(x),F(y)) for x,y in [(-2,0),(-2,0),(2,0),(2,0),(0,0),(0,0),(0,-2),(0,2)]],
[(F(x),F(y)) for x,y in [(-2,-1),(-1,2),(0,-2),(2,1),(3,-1),(0,0),(0,0),(1,3)]],
[(F(x),F(y)) for x,y in [(1,0),(1,0),(1,0),(1,0),(0,1),(0,1)]],
[(F(x),F(y)) for x,y in [(0,0),(0,0),(0,0),(0,0)]]
]:
  d=len(points)
  for w in [(F(0),F(0)),(F(1),F(0)),(F(0),F(1)),(F(1,2),F(-1,3)),(F(4),F(4))]:
    K,u=mink(points,w)
    shifted=[(x-w[0],y-w[1]) for x,y in points]
    inds=sorted(range(d),key=lambda j:dd(u,shifted[j])<0)
    req(sum(dd(u,v)>=0 for v in shifted)==K,'exact all-phase minimizing direction')
    for g in range(d+1):
      keep=inds[g:];new=[points[j] for j in keep]
      req(mink(new,w)[0]==max(K-g,0),'exact worst deletion scalar rank including zero')
      nonneg=[j for j in keep if dd(u,shifted[j])>=0]
      for p in range(d+1):
        hit=set(nonneg[:p]);t=(max([dd(u,shifted[j]) for j in hit]+[F(0)])+1)/dd(u,u)
        edited=[(points[j][0]-t*u[0],points[j][1]-t*u[1]) if j in hit else points[j] for j in keep]
        req(mink(edited,w)[0]==max(K-g-p,0),'exact worst simultaneous deletion and low-rank perturbation')
# Normal diagonal arbitrary rational rotated subspaces: independent exact
# directional matrix interlacing (sampled rational phases; not an all-phase approximation).
for n in (3,4,5):
    A=diag([F(j-2,3) for j in range(n)]);Q=I(n)
    for j in range(n-1):Q=mm(Q,rot(n,j,j+1,F(3,5),F(4,5)))
    for g in range(n):
      X=select(Q,list(range(n)),list(range(g,n)));A_G=mm(mm(tr(X),A),X)
      for c,s in phases:
        for y in (F(-1,3),F(0),F(1,3)):
          na=ncount(H(realify(A),phase(n,c,s)),y)
          ng=ncount(H(realify(A_G),phase(n-g,c,s)),y)
          req(max(na-g,0)<=ng<=na,'exact arbitrary rational deletion interlacing')

# Directionally sharp *actual compression* boundary fixture J_2 tensor I_K,
# all phases rational. No need to compute irrational normalized vectors:
# Gram=2I, compressed matrix divided by 2 is the exact normalized compression.
for K in (1,2,3,4):
  n=2*K;A0=zeros(n)
  for j in range(K):A0[K+j][j]=1
  A=realify(A0)
  for c,s in phases:
    ZK=phase(K,c,s);J=I(2*K)
    # reorganize to date-major complex realification: top and bottom each 2K.
    AA=zeros(4*K)
    for j in range(2*K):AA[2*K+j][j]=1
    XX=J+tr(ZK);ZZ=zeros(4*K)
    # phase on both date blocks
    for i in range(2*K):
      for j in range(2*K):ZZ[i][j]=ZZ[i+2*K][j+2*K]=ZK[i][j]
    req(mm(tr(XX),XX)==scale(J,2),'exact boundary compression orthogonality')
    req(mm(mm(tr(XX),AA),XX)==ZK,'exact scalar boundary phase compression')
    req(ncount(H(AA,ZZ),F(1,2))==K,'weak boundary multiplicity')
    req(ncount(H(AA,ZZ),F(1,2),True)==0,'strict boundary negative atom')

# Exact defect-minimal completion and exact spatial realization of nonnormal
# targets, using date-block embedding of completed unitary in J_2⊗I_s.
for k in (1,2,3,4):
  for q in range(k+1):
    for seed in range(2):
      U=I(2*k);V=I(2*k)
      for j in range(k-1):
        U=mm(U,realify(rot(k,j,j+1,F(3,5),F(4,5))))
        V=mm(V,realify(rot(k,j,k-1,F(5,13),(-1)**seed*F(12,13))))
      U=mm(phase(k,F(3,5),F(4,5)),U)
      s=k+q;L0=I(s);sig=[F(3,5) if (j+seed)%2 else F(5,13) for j in range(q)]
      for j,t in enumerate(sig):
        d=F(4,5) if t==F(3,5) else F(12,13)
        L0[j][j]=t;L0[j][k+j]=d;L0[k+j][j]=d;L0[k+j][k+j]=-t
      L=realify(L0);idx=list(range(k))+list(range(s,s+k))
      UL=I(2*s);VR=I(2*s)
      for i,a in enumerate(idx):
        for j,b in enumerate(idx):UL[a][b]=U[i][j];VR[a][b]=V[j][i]
      L=mm(mm(UL,L),VR)
      req(mm(tr(L),L)==I(2*s) and mm(L,tr(L))==I(2*s),'exact defect unitary completion')
      B=select(L,idx,idx);Ddef=sub(I(2*k),mm(tr(B),B))
      req(rank(Ddef)==2*q and inertia(Ddef)[1]==0,'exact defect minimal auxiliary rank')
      if mm(tr(B),B)!=mm(B,tr(B)):req(True,'genuinely nonnormal exact targets')
      # Add two complex garbage coordinates and a huge rank-one complex perturbation.
      N=4*s+4;A=zeros(N);X=zeros(N,2*k)
      for j in range(2*s):A[2*s+j][j]=1
      WW=I(2*s)+tr(L)
      for i in range(4*s):
        for j,a in enumerate(idx):X[i][j]=WW[i][a]
      req(mm(tr(X),X)==scale(I(2*k),2),'exact spatial embedding after deletion')
      req(mm(mm(tr(X),A),X)==B,'exact target B/2 spatial compression')
      Rm=zeros(N);Rm[0][-4]=10000;Rm[s][-2]=10000
      req(rank(Rm)==2 and not any(any(row) for row in mm(Rm,X)),'exact huge complex rank-one perturbation kernel')
      req(mm(mm(tr(X),add(A,Rm)),X)==B,'same target after large perturbation')
      req(mm(A,A)==zeros(N),'one-step ambient nilpotency')
      if norm2(mm(B,B))>0:req(True,'negative iteration exact nonzero target square')

# Exact complex directional count interlacing for nonnormal rank-p additive
# perturbations, and unrestricted/contractive erasure at inclusive thresholds.
for n in (2,3,4):
  U=I(n);V=I(n)
  for j in range(n-1):
    U=mm(U,rot(n,j,j+1));V=mm(V,rot(n,j,n-1,F(5,13),F(12,13)))
  A=mm(mm(U,diag([F(j+1,n+1) for j in range(n)])),tr(V))
  for p in range(n+1):
    Rm=zeros(n)
    for j in range(p):Rm[j][(j+1)%n]=F(12+j,3)
    req(rank(Rm)==p,'exact rank-p fixture')
    for c,s in phases:
      z=phase(n,c,s);HH=H(realify(A),z);HH2=H(realify(add(A,Rm)),z)
      for y in (F(-1,3),F(0),F(1,3),F(1,2),F(1)):
        a=ncount(HH,y);b=ncount(HH2,y)
        req(abs(a-b)<=p,'exact rank-p directional interlacing')
# Sharp rank-one vs rank-two Hermitian change; threshold equality matters.
AA=zeros(2);RR=[[F(0),F(1)],[F(0),F(0)]]
req(rank(RR)==1 and rank(add(RR,tr(RR)))==2,'rank-one perturbation Hermitian rank two')
HH=H(realify(RR),phase(2,F(1),F(0)))
req(ncount(HH,F(1,2))==1 and ncount(HH,F(1,2),True)==0,'inclusive perturbation equality atom')
# Erasure at a known diagonal direction of a genuine nonnormal contraction.
for a in (F(1,4),F(1,3),F(1,2)):
  for b in (F(-1,4),F(-1,5)):
    for t in (F(1,5),F(1,7)):
      A=[[a,t],[-t,b]];P=diag([F(1),F(0)]);G=sub(I(2),P)
      req(inertia(sub(I(2),mm(tr(A),A)))[1]==0,'exact erasure input contraction')
      y=a;z=phase(2,F(1),F(0));req(ncount(H(realify(A),z),y)==1,'inclusive erasure input count')
      A2=sub(A,scale(P,3));req(rank(sub(A,A2))==1 and ncount(H(realify(A2),z),y)==0,'unrestricted exact minimal-rank erasure')
      A3=mm(mm(G,A),G)
      req(rank(sub(A,A3))==2 and inertia(sub(I(2),mm(tr(A3),A3)))[1]==0 and ncount(H(realify(A3),z),y)==0,'contractive rank-two erasure construction')

print(json.dumps({'arithmetic':'exact Fraction, rational congruence inertia, directed rational trig brackets and exact all-phase diagonal sign cells','counts':dict(C),'total':sum(C.values()),'native_tower_simulated':False},sort_keys=True))
