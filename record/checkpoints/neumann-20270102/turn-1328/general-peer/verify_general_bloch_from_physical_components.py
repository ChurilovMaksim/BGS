"""Independent finite checks of 7f038aea. Does not certify asymptotic trace-nullity."""
import collections, itertools as it, json, math
from fractions import Fraction as F
import numpy as np
from sympy import Matrix, eye, zeros
checks=collections.Counter()
def guard(name, ok):
    if not bool(ok): raise ArithmeticError(name)
    checks[name]+=1
def power2(A,n):
    if not n:return ((1,0),(0,1))
    v=power2(A,n//2);sq=mul(v,v);return mul(sq,A) if n%2 else sq
def mul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mm(C,x):return tuple(a*x[0]+b*x[1] for a,b in C)
def times(A,m):return tuple(tuple(x-(i==j) for j,x in enumerate(row)) for i,row in enumerate(power2(A,m)))
def lift_kernel(C):
    (a,b),(c,d)=C;s=a*d-b*c;D=abs(s);sgn=1 if s>0 else -1
    cols=tuple(tuple(sgn*y for y in u) for u in [(d,-c),(-b,a)])
    pts={(0,0)};q=[(0,0)]
    while q:
        x=q.pop()
        for v in cols:
            u=tuple((xx+yy)%D for xx,yy in zip(x,v))
            if u not in pts:pts.add(u);q.append(u)
    guard("full determinant-sized torus lift",len(pts)==D)
    return D, sorted(pts),tuple((sgn*z,sgn*t) for z,t in ((d,-b),(-c,a)))
rcts=[(F(0),F(1),F(0),F(1)),(F(1,7),F(2,7),F(3,8),F(7,8)),(F(0),F(1,4),F(1,2),F(11,12)),(F(1,10),F(1,9),F(0),F(1,15))]
def inr(x,y,r,D):return r[0]*D<=x<r[1]*D and r[2]*D<=y<r[3]*D
for A,ms in [(((3,4),(2,3)),(1,2,3)),(((3,-4),(-2,3)),(1,2,3)),(((-3,-4),(-2,-3)),(1,2)),(((5,2),(12,5)),(1,2))]:
 for m in ms:
    C=times(A,m);D,pts,M=lift_kernel(C)
    coords=[mm(C,p) for p in pts]
    for v in coords:guard("authentic returning twist",not(v[0]%D or v[1]%D))
    for N in (3,5,9):
     # Independent coset counts at scale 1/N vs direct x and displacement on actual lift.
     cc=[collections.Counter() for r in rcts]
     for p,w in zip(pts,coords):
        g=tuple((z//D)%N for z in w)
        for t,r in enumerate(rcts):
            if inr(*p,r,D):cc[t][g]+=1
     for g in it.product(range(N),repeat=2):
        v=mm(M,g);lst=[]
        for x,y in pts:
            px=(v[0]+N*x)%(N*D);py=(v[1]+N*y)%(N*D)
            if px<D and py<D:lst.append((px,py))
        for t,r in enumerate(rcts):
            guard("rescaled full coset label, seam and rectangle",cc[t][g]==sum(inr(*p,r,D) for p in lst))
     guard("adverse unconditional product already false at finite size",
         any(c.get(g,0)*N*N!=D for g in it.product(range(N),repeat=2) for c in cc[:1]) or D%(N*N)==0)
# Genuine hyperbolic, symplectic Jordan block P*K and not just an abstract repeated diagonal group.
P=Matrix([[3,4],[2,3]]);K=Matrix([[2,0],[0,0]]);J=Matrix.vstack(Matrix.hstack(zeros(2),eye(2)),Matrix.hstack(-eye(2),zeros(2)))
H=Matrix.vstack(Matrix.hstack(P,P*K),Matrix.hstack(zeros(2),P.inv().T))
guard("true symplectic Jordan lifted degree",H.T*J*H==J and not any(y%2 for y in H-eye(4)))
poly=H**2-6*H+eye(4)
guard("adverse repeated factor is not diagonalizable", poly!=zeros(4) and poly**2==zeros(4))
for t in range(1,7):
    C=(H**(2*t)-eye(4)); a=int((P**t)[1,0]); cc=C.tolist()
    for v in it.product(range(-2,3),repeat=4):
        if not any(v):continue
        w=tuple(int(sum(y*z for y,z in zip(row,v))) for row in cc)
        if any(v[2:]): guard("nonzero projected Jordan lower",sum(y*y for y in w[2:])>=(2*a)**2)
        else:guard("lower invariant Jordan layer",sum(y*y for y in w[:2])>=(2*a)**2 and w[2:]==(0,0))
for N in (5,7,9,13):
    ii=np.arange(N);zz=np.exp(2j*np.pi*ii/N);X=np.roll(np.eye(N),-1,axis=1).astype(complex);Z=np.diag(zz)
    modes=[np.linalg.matrix_power(X,a)@np.linalg.matrix_power(Z,b) for a,b in it.product(range(N),repeat=2)]
    cat=np.exp(2j*np.pi*((-pow(8,-1,N)*(3*ii[:,None]**2-2*ii[:,None]*ii[None,:]+3*ii[None,:]**2))%N)/N)/np.sqrt(N)
    guard("literal modular cat unitarity",np.max(abs(cat.conj().T@cat-np.eye(N)))<1e-12)
    z=[.06,.27,.39,.91];rr=2
    mats=[]
    for lam in z:
        kick=np.diag(np.exp(1j*N*.57*np.cos(2*np.pi*(ii+lam)/N)))
        mats.append(kick@cat@kick@cat.conj().T)
    for i,z0 in enumerate(z):
        for j,z1 in enumerate(z):
            guard("Duhamel real fixed strength actual kick variation",np.linalg.norm(mats[i]-mats[j],ord=2)<=4*np.pi*.57*abs(z0-z1)+2e-13)
        U=mats[i]; coeff=np.array([np.trace(W.conj().T@U)/N for W in modes])
        guard("complete Weyl expansion unit mass",abs(sum(abs(coeff)**2)-1)<1e-12)
        for v in (0,1,7):
            T=np.linalg.matrix_power(cat,v);V=T@U@T.conj().T
            cv=np.array([np.trace(W.conj().T@V)/N for W in modes])
            lhs=np.mean([abs(np.trace(U.conj().T@W@V@W.conj().T)/N)**2 for W in modes])
            rhs=sum(abs(coeff*cv)**2)
            guard("full all-character Parseval at scalar and nonscalar bare steps",abs(lhs-rhs)<1e-12 and lhs<=max(abs(coeff)**2)+1e-12)
            if v==0:guard("adverse deleting physical character fails at scalar bare step",1-lhs>1e-3)
    # Finite trace-null input is not an all-map algebraic fact: translation is its own Weyl with modulus one.
    a,b=1,2;V=modes[a*N+b];guard("adverse affine coincidence kills trace null premise",abs(np.trace(V.conj().T@V)/N-1)<1e-12)
print(json.dumps({"strict_cases":sum(checks.values()),"groups":dict(checks),"negative_classes":5,"quantifies":"independent finite physical/coset/Jordan controls, not asymptotic proof"},sort_keys=True,indent=2))
