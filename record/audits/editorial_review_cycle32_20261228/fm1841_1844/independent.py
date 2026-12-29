#!/usr/bin/env python3
"""Independent exact finite controls for TRACE1841--1844.
Prior independent matrix primitives; new rational block, matching, occupancy,
dyadic, and symbolic holonomy tests. No native tower simulation; fail closed -O.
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
from math import ceil
from collections import defaultdict
def block(A,rows,cols):return [[A[i][j] for j in cols] for i in rows]
def inv(A):
    A=[[F(x) for x in row]+r for row,r in zip(A,I(len(A)))];n=len(A)
    for j in range(n):
        k=next((k for k in range(j,n) if A[k][j]),None)
        if k is None:raise ArithmeticError('singular inverse')
        A[j],A[k]=A[k],A[j];v=A[j][j];A[j]=[x/v for x in A[j]]
        for k in range(n):
            if k!=j and A[k][j]:
                v=A[k][j];A[k]=[x-v*y for x,y in zip(A[k],A[j])]
    return [r[n:] for r in A]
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
def sym(A):return scale(add(A,tr(A)),F(1,2))
def psd(A,label):req(inertia(A)[1]==0,label)
def cols(n,ids):return [[F(int(i==j)) for j in ids] for i in range(n)]
def H(A,h):return scale(inv(sub(I(len(A)),scale(A,1-h))),h)
def frob(A):return norm2(A)
def outer(v,w):return [[a*b for b in w] for a in v]
def flat(A):return [a for row in A for a in row]
def ptt(A,n):
    return [[sum(A[i*n+k][j*n+k] for k in range(n)) for j in range(n)] for i in range(n)]
def orth(n,seed):
    U=I(n)
    for j in range(n):
        for k in range(j+1,n):
            U=mm(U,rot(n,j,k,F(3,5) if (j+k+seed)%2 else F(5,13), F(4,5) if (j+k+seed)%2 else -F(12,13)))
    return U
phases=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(-5,13),F(12,13))]

# Exact rational complex arbitrary-port unitary graph and radial comparison,
# including h=1/2, very small h and genuinely stationary swap.
fixtures=[(orth(n,seed),d) for n,d in ((3,1),(4,1),(4,2)) for seed in range(2)]
fixtures.append(([[F(0),F(1)],[F(1),F(0)]],1))
for U,d in fixtures:
  n=len(U);p=list(range(d))+list(range(n,n+d));r=[i for i in range(2*n) if i not in p];idx=p+r
  for c,s in phases:
    V0=mm(phase(n,c,s),realify(U));V=block(V0,idx,idx)
    req(mm(tr(V),V)==I(2*n),'exact complex unitary')
    A=block(V,list(range(2*d)),list(range(2*d)));B=block(V,list(range(2*d)),list(range(2*d,2*n)))
    Cb=block(V,list(range(2*d,2*n)),list(range(2*d)));D=block(V,list(range(2*d,2*n)),list(range(2*d,2*n)))
    rho=next((x for x in [F(3,4),F(9,10),F(99,100),F(999,1000),F(99999,100000)] if inertia(sub(scale(I(2*d),x*x),mm(tr(A),A)))[1]==0),None)
    if rho is None:continue
    X=mm(inv(sub(I(2*d),A)),B);W=add(D,mm(Cb,X))
    req(mm(tr(W),W)==I(len(W)),'exact Schur exterior unitary')
    J=cols(2*n,list(range(2*d,2*n)));inc=cols(2*n,list(range(2*d)))
    Z=add(J,mm(inc,X))
    req(mm(sub(I(2*n),V),Z)==mm(J,sub(I(len(W)),W)),'exact static graph')
    for h in (F(1,2),F(1,7),F(1,41),F(1,10000)):
      HV=H(V,h);HW=H(W,h);GV=mm(HV,tr(HV));GW=mm(HW,tr(HW))
      req(mm(tr(HV),HV)==GV,'exact resolvent normality')
      req(mm(HV,J)==add(mm(J,HW),mm(mm(sub(I(2*n),HV),inc),mm(X,HW))),'exact radial graph identity')
      K=sub(I(2*d),mm(mm(tr(inc),HV),inc))
      psd(sub(sym(K),scale(I(2*d),(1-rho)/3)),'exact uniform radial accretivity')
      jh=trace(mm(mm(tr(inc),GV),inc))
      req(jh==frob(mm(tr(inc),HV))==frob(mm(HV,inc)),'exact equal row column pin-weighted HS')
      E=sub(HV,mm(mm(J,HW),tr(J)));Fgram=sub(GV,mm(mm(J,GW),tr(J)))
      req(rank(E)<=4*d,'exact complex rank at most 2d')
      req(frob(E)<=(1+4*(3/(1-rho))**2)*jh,'exact HS rank-controlled comparison')
      BB=mm(mm(J,HW),tr(J))
      req(Fgram==add(mm(E,tr(HV)),mm(BB,tr(E))),'exact positive Gram telescope')
      psd(sub(I(2*n),GV),'exact normalized radial resolvent contraction')
# Exact scalar accretivity over a broader directed rational phase/radius grid.
for den in (2,3,7,13,31):
  for j in range(den+1):
    t=F(j,den);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
    for h in (F(1,2),F(1,41),F(1,1000)):
      r=1-h;D=1+r*r-2*r*c
      lhs=r*(1+r)*(1-c)/D
      req(lhs>=r*(1-c)/(1+r),'scalar accretivity rational phase')

# Stationary matching and partial traces for rational orthogonal Floquet bases.
# Coefficients and projections are exact real matrices, valid upon complexification.
for n in (3,4,5):
  U=orth(n,0);Hh=[[x*x for x in row] for row in U];eps=max(max(row) for row in Hh)
  labels=(0,1,2,4,6)[:n];basis=[list(c) for c in zip(*U)]
  for ell in range(-7,8):
    pairs=[(a,b) for a,b in product(range(n),repeat=2) if labels[a]-labels[b]==ell]
    M=len(pairs);req(len({a for a,b in pairs})==M==len({b for a,b in pairs}),'exact partial injective matching')
    if not M:continue
    es=[outer(basis[a],basis[b]) for a,b in pairs]
    ds=[diag([A[i][i] for i in range(n)]) for A in es]
    Evec=tr([flat(A) for A in es]);S=tr([flat(sub(A,D)) for A,D in zip(es,ds)])
    Cmat=[[A[i][i] for A in es] for i in range(n)]
    req(mm(tr(S),S)==sub(I(M),mm(tr(Cmat),Cmat)),'exact stationary centered Gram before scalar removal')
    target=zeros(n)
    for a,b in pairs:target=add(target,outer(basis[a],basis[a]))
    req(ptt(mm(Evec,tr(Evec)),n)==target,'exact stationary incidence marginal')
    for i in range(n):req(sum(x*x for x in Cmat[i])<=eps,'exact partial matching row mass epsilon')
    for j in range(M):req(sum(Cmat[i][j]**2 for i in range(n))<=eps,'exact partial matching column mass epsilon')
    sumdd=zeros(n);cross=zeros(n)
    for A,D in zip(es,ds):
        sumdd=add(sumdd,mm(D,tr(D)));cross=add(cross,mm(A,tr(D)))
    psd(sub(scale(I(n),eps),sumdd),'exact diagonal conditional expectation mass')
    psd(sub(scale(I(n),eps),mm(tr(cross),cross)),'exact operator CS cross bound')
    Bvec=[]
    for i in range(n):
        Bi=zeros(n)
        for j,A in enumerate(es):Bi=add(Bi,scale(A,Cmat[i][j]))
        Bvec.append(Bi)
    BB=zeros(n);res=zeros(n)
    for Bi in Bvec:
        BB=add(BB,mm(Bi,tr(Bi)));Di=diag([Bi[i][i] for i in range(n)]);Q=sub(Bi,Di);res=add(res,mm(Q,tr(Q)))
    psd(sub(scale(I(n),eps),BB),'exact weighted partial permutation contraction')
    req(ptt(mm(mm(S,mm(tr(Cmat),Cmat)),tr(S)),n)==res,'exact Gram correction partial trace')
    psd(sub(scale(I(n),4*eps),res),'exact 4epsilon correction bound')
    if ell==0:
      J0=[[F(1,n)]*n for _ in range(n)];C0=sub(I(n),J0)
      Efull=mm(mm(Evec,C0),tr(Evec));S0=mm(S,C0)
      req(S0==S and mm(S,Cmat)==mm(S,sub(Cmat,J0)),'exact scalar direction removed')
      K=[[F(int(i==j)-int(i==n-1)) for j in range(n-1)] for i in range(n)]
      S1=mm(S,K);Pdiag=diag([F(int(i//n==i%n)) for i in range(n*n)])
    else:Efull=mm(Evec,tr(Evec));S1=S
    Wproj=mm(mm(S1,inv(mm(tr(S1),S1))),tr(S1))
    req(mm(Wproj,Wproj)==Wproj and Wproj==tr(Wproj),'exact projected exterior span')
    psd(sub(Wproj,mm(S,tr(S))),'exact positive inverse Gram correction')
    if ell==0:
      Delta=sub(Efull,Wproj);D2=mm(Delta,Delta);EPE=mm(mm(Efull,Pdiag),Efull)
      for k in range(1,n+1):req(trace(powers(D2,k)[-1])==2*trace(powers(EPE,k)[-1]),'exact duplicated squared principal-angle power sums')
      EI=outer([F(int(i//n==i%n)) for i in range(n*n)],[F(int(i//n==i%n),n) for i in range(n*n)])
      req(ptt(EI,n)==scale(I(n),F(1,n)) and trace(EI)==1,'exact stationary scalar marginal normalization')

# Sparse heavy-cell selection, quadratic mass vs sublinear cardinality,
# exact weighted sign energy (coincident/quarter-root phase controls).
def w(m,N):return 16*max(F(0),1-4*abs(F(m,N)-F(3,2)))**2
def ceil_sqrt(x):
    y=isqrt((x.numerator)//x.denominator)
    return y if y*y==x else y+1
for k in (8,16,32,64,128):
  N=k*k
  for big in (k,min(N,4*k),N):
    bins=[big]+[1]*(N-big)+[0]*(big-1);req(sum(bins)==N,'exact occupancy mass')
    A=k//2;heavy=[v for v in bins if v>A];target=F(N,2);sel=[];mass=0
    for v in heavy:
      if mass>=target:break
      if mass+v*v<target:sel.append(v);mass+=v*v
      else:
        z=ceil_sqrt(target-mass);req(z<=v,'final partial heavy bin fits');sel.append(z);mass+=z*z
    req(mass>=target,'selected sparse quadratic mass')
    req(sum(sel)<=target/A+ceil_sqrt(target),'selected sparse cardinality bound')
    K=45
    fine=[]
    for v in sel:fine.extend([v//K+int(j<v%K) for j in range(K)])
    req(sum(v*v for v in fine)*K>=mass,'exact fine-cell CS mass')
    energy=sum(w(m,N) for m in range((5*N+3)//4,7*N//4+1))*mass/N**2
    req(energy>F(1,2),'coincident selected positive canonical energy')
    if big==k:req(F(sum(v*v for v in bins),N)<2 and F(big*big,N)==1,'bounded cap nonUI cluster')
    # Full band vs parity-only kernel at antipodal phase: cancellation in full
    # alternating sum, no cancellation in even-only band.
    ms=range((5*N+3)//4,7*N//4+1);full=sum((-1)**m*w(m,N) for m in ms);even=sum(w(m,N) for m in ms if m%2==0)
    req(full==F(64,N) and even>N,'antipodal alias negative to parity-only full kernel')

# Nonaligned rational bins, including exact boundary points and circular seam.
# Quarter-root arrays supply exact integer Fourier powers and Parseval energies.
def fine(x,N,o=F(0)):return ((x-o)%1*N).__floor__()
def four(k,m):return [(1,0),(0,1),(-1,0),(0,-1)][(k*m)%4]
for N in (129,257,397,512,730):
  for k in (min(N,129),min(N,259),N):
    xs=[F(1,4)]*k+[F(j%4,4) for j in range(N-k)]
    vals=Counter(int(4*x) for x in xs)
    pm={}
    for m in range(1,(N+3)//4):
      re=sum(k*four(a,m)[0] for a,k in vals.items());im=sum(k*four(a,m)[1] for a,k in vals.items());pm[m]=re*re+im*im
    E=sum(F(v,m) for m,v in pm.items())
    for o in (F(0),F(1,3*N),F(2,3*N)):
      bins=defaultdict(list)
      for x in xs:bins[fine(x,N,o)].append(x)
      cnt=Counter();M=8;sumtest=0
      while M<=N:
        K=M//4;nc=Counter(fine(x,M) for x in xs);assigned=Counter();Q=F(0)
        for t,bb in bins.items():
          if len(bb)*M<=64*N:continue
          cnt[t]+=1
          hist=Counter(fine(x,M) for x in bb)
          req(len(hist)<=2,'exact fine coarse intersections including boundary')
          c,z=hist.most_common(1)[0];req(2*z>=len(bb),'majority fine bin assignment')
          assigned[c]+=len(bb)
        req(all(z<=2*nc[c] for c,z in assigned.items()),'total heavy assigned mass at most 2 coarse count')
        A=sum(len(bb)**2 for t,bb in bins.items() if len(bb)*M>64*N)
        Q=2*sum(F(pm[m]*(K-m)**2,K**4) for m in range(1,K))
        req(A<=256*M*Q<=F(2048,K)*sum(pm[m] for m in range(1,K)),'exact centered Fejer Parseval bound')
        sumtest+=A;M*=2
      req(sumtest<=4096*E,'exact summed prefix harmonic bound')
      for t,bb in bins.items():req(128*2**cnt[t]>=len(bb),'exact dyadic logarithmic multiplicity')
# Dense exhaustive dyadic multiplicities, no floating logarithms.
for N in range(1,1000):
    M=[];z=8
    while z<=N:M.append(z);z*=2
    for k in (1,min(N,128),min(N,129),N,max(1,N//3),max(1,N//2)):
        q=sum(k*m>64*N for m in M);req(128*2**q>=k,'all-level dyadic count arithmetic')
for m in range(1,1200):
    req(sum(F(1,2**j) for j in range(1,24) if 2**j>m)<=F(2,m),'exact harmonic dyadic multiplicity')
# Nonaligned fine bins which genuinely straddle a coarse boundary, including
# periodically wrapping at the seam (arithmetic only, not a Fourier model).
for N,M in ((13,8),(33,16),(129,64),(263,128)):
  for u in (F(0),F(1,M),F(M-1,M)):
    x=[(u-F(1,8*N))%1,u,(u+F(1,8*N))%1]
    o=(u-F(1,4*N))%1;req(len(set(fine(t,N,o) for t in x))==1,'one straddling fine cell')
    req(len(set(fine(t,M) for t in x))==2,'exact straddling two coarse cells')

# Independent symbolic physical Fourier recomputation: build ordinary score
# by convolution of its trigonometric factors (not the registered raw-list loop).
import sympy as sp
z=sp.sqrt(2);Q=sp.Rational;ii=sp.I
def plus(P,R):
    A=defaultdict(lambda:sp.S(0),P)
    for u,v in R.items():A[u]+=v
    return {u:sp.simplify(v) for u,v in A.items() if v}
def prodpoly(P,R):
    A=defaultdict(lambda:sp.S(0))
    for (a,b),v in P.items():
      for (c,d),x in R.items():A[(a+c,b+d)]+=v*x
    return {u:sp.simplify(v) for u,v in A.items() if v}
def sc(P,c):return {u:c*v for u,v in P.items()}
c7={(-7,0):Q(1,2),(7,0):Q(1,2)};c1={(-1,0):Q(1,2),(1,0):Q(1,2)}
rr=prodpoly(plus({(0,0):1},sc(c7,-1)),plus({(0,0):1},c1))
rh={u:(-1 if u[0]%2 else 1)*v for u,v in rr.items()}
ss={(-1,0):ii/2,(1,0):-ii/2}
phase0=(-3+4*ii)/5;cp={(0,-1):phase0/2,(0,1):sp.conjugate(phase0)/2}
g=plus(plus(c7,sc(rr,Q(1,10))),plus(sc(prodpoly(rr,ss),Q(1,100)),sc(prodpoly(rh,cp),Q(1,100))))
g.pop((0,0));req(len(g)==32 and sp.simplify(g[(9,0)]-ii/800)==0,'exact ordinary convolution coefficient inventory')
T=lambda u,sgn:(3*u[0]+2*sgn*u[1],4*sgn*u[0]+3*u[1])
Ff={sgn:{u:sp.expand(ii*(u[0]+sgn*u[1]/z)*v) for u,v in g.items()} for sgn in (-1,1)}
def corr(a,b,t):
    v=sp.S(0)
    for u,x in Ff[a].items():
      p=u
      for _ in range(abs(t)):p=T(p,1 if t>0 else -1)
      if p in Ff[b]:v+=x*sp.conjugate(Ff[b][p])
    return sp.simplify(v)
D0=corr(-1,-1,0);req(D0==corr(1,1,0)==Q(1598289,80000),'exact ordinary area variance')
C0=corr(-1,-1,1);req(C0==corr(1,1,1)==Q(-7,4000000),'exact ordinary one-lag self covariance')
C1=corr(-1,1,1);req(sp.simplify(C1+Q(21,4000000)+7*z/2000000)==0,'exact ordinary interface covariance')
for t in range(2,32):
  for a,b in product((-1,1),repeat=2):req(corr(a,b,t)==0 and corr(a,b,-t)==0,'exact high-lag correlation zero')
la=3+2*z;h=3-2*z
for bm,bp,goal in ((2*z,2*z,Q(7,125000)+Q(29967903,250000)*z),(z-1,z+1,Q(9989301,2000000)*z)):
    out=sp.simplify((bm**2*(D0+2*h*C0)+bp**2*h**2*(D0+2*h*C0))/(1-h*h)+2*bm*bp*h*C1)
    req(sp.simplify(out-goal)==0,'exact parity-resolved infinite two-lag variance')
# Geometry independently from integer matrix powers and exact algebraic q.
Rmat=sp.Matrix([[3,4],[2,3]]);e1=sp.Matrix([1,0]);vp=sp.Matrix([1,1/z]);vm=sp.Matrix([1,-1/z])
for m in range(2,18):
    k=m//2
    if m%2==0:
        q=sp.simplify((la**k-la**(-k))/(4*z));bm=bp=2*z
    else:
        q=sp.simplify(sum(la**t for t in range(-k,k+1)));bm=z-1;bp=z+1
    req(q.is_Integer and q>0,'exact recentered geometry q integer')
    for l in (0,k,m-1):
        a=Rmat**(l-k)*e1/q;b=(bm*la**(-l)*vm+bp*la**(l-m)*vp)/(1-la**(-m))
        req(all(sp.simplify(x)==0 for x in a-b),'exact parity-ray endpoint lift')
print(json.dumps({'arithmetic':'exact Fraction, rational inertia and inverse, integer occupancy and SymPy quadratic-field Fourier identities',
                  'counts':dict(C),'total':sum(C.values()),'native_tower_simulated':False},sort_keys=True))
