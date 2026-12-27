"""Independent exact finite constituents; no asymptotic/conditional-flatness proof."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
from math import comb, factorial
import sympy as s
I=s.I
Q=s.Rational
def simpl(A):return A.applyfunc(s.expand)
# TRACE057: exact finite Neumann coefficients for strict upper triangular F.
# Independent averaging via monomial orthogonality, no phase quadrature.
checks=0
for n in range(2,6):
    Fm=s.Matrix([[Q(1,4*n)*(1+I*((i+j)%2)) if i<j else 0 for j in range(n)] for i in range(n)])
    assert all(sum(abs(s.re(Fm[i,j]))+abs(s.im(Fm[i,j])) for j in range(n))<1 for i in range(n))
    assert all(sum(abs(s.re(Fm[i,j]))+abs(s.im(Fm[i,j])) for i in range(n))<1 for j in range(n))
    H=s.eye(n)-Fm.H*Fm; G=s.eye(n)-Fm*Fm.H
    # Sum over strictly increasing index paths; K=(I-DF)^-1 D.
    coef={}
    for mask in range(1,1<<n):
        path=[i for i in range(n) if mask>>i&1]
        M=s.zeros(n); c=s.prod(Fm[i,j] for i,j in zip(path,path[1:]))
        M[path[0],path[-1]]=c;coef[mask]=M
    assert simpl(sum((A.H*H*A for A in coef.values()),s.zeros(n)))==s.eye(n)
    assert simpl(sum((A*G*A.H for A in coef.values()),s.zeros(n)))==s.eye(n)
    for B in [s.eye(n),s.ones(n),s.Matrix([[Q(i+1,j+1)+I*Q(j+1,i+1) for j in range(n)] for i in range(n)])]:
        var=s.simplify(sum(s.trace(B*A)*s.conjugate(s.trace(B*A)) for A in coef.values()))
        bound1=s.simplify(s.trace(B*H.inv()*B.H))
        bound2=s.simplify(s.trace(B.H*G.inv()*B))
        assert var<=bound1 and var<=bound2
        checks+=1
print('TRACE057 exact nilpotent covariance/energy controls',checks)
# TRACE058 diagonal unitary gives exact Binomial arc-count factorials.
for n in range(1,25):
    for p in (Q(1,7),Q(1,2),Q(1,11)):
        for k in range(1,min(n,5)+1):
            moment=sum(Q(comb(n,j))*p**j*(1-p)**(n-j)*Q(factorial(j),factorial(j-k)) for j in range(k,n+1))
            assert moment==Q(factorial(n),factorial(n-k))*p**k <= (n*p)**k
print('TRACE058 exact diagonal Binomial factorial moment checks')
# TRACE059 weighted logarithm derivative with genuinely noncommuting S,H.
r=s.symbols('r', real=True)
S=s.Matrix([[Q(3,5),Q(4,5)],[-Q(4,5),Q(3,5)]])
H=s.diag(1,3);D=s.diag(I,-1);F=D*S*s.diag(r,r**3)
A=s.eye(2)-F
assert s.simplify(-r*s.diff(A.det(),r)/A.det()-s.trace(H*(A.inv()-s.eye(2))))==0
print('TRACE059 exact noncommuting weighted log derivative PASS')

# TRACE060 exact phase moments via independent residue computation.
w=s.symbols('w')
def mu(a,p,r):
    if p==r==0:return 1
    if p==0 or r==0:return 0
    # Laurent residue: coefficient of (w-conj(a))^(r-1) in
    # w^(p-1)(1-aw)^(-p), expanded by the binomial theorem.
    d=s.expand(1-a*s.conjugate(a))
    return s.expand(sum(comb(p-1,j)*s.conjugate(a)**(p-1-j)*comb(p+r-2-j,r-1-j)*a**(r-1-j)/d**(p+r-1-j) for j in range(min(p-1,r-1)+1)))
for a in (Q(1,3)+I/5,Q(-2,5),Q(0)):
    d=1-a*s.conjugate(a)
    assert s.simplify(mu(a,1,1)-1/d)==0
    assert s.simplify(mu(a,2,1)-s.conjugate(a)/d**2)==0
    assert s.simplify(mu(a,2,2)-(1+a*s.conjugate(a))/d**3)==0
    assert s.simplify(mu(a,3,1)-s.conjugate(a)**2/d**3)==0

def p_mul(A,B):
    out={}
    for (a,b),X in A.items():
        for (c,d),Y in B.items():
            key=(a+c,b+d)
            out[key]=out.get(key,s.zeros(X.rows,Y.cols))+X*Y
    return {k:simpl(v) for k,v in out.items()}
def p_eval(A,a):return simpl(sum((mu(a,p,r)*M for (p,r),M in A.items()),s.zeros(next(iter(A.values())).rows,next(iter(A.values())).cols)))
for n in (2,3,4):
    z=s.Matrix([Q(i+1)*(1+I*(i%2)) for i in range(n)])
    S=simpl(s.eye(n)-2*z*z.H/s.expand((z.H*z)[0]))
    assert simpl(S*S.H)==s.eye(n)
    C=s.Matrix([[Q(i+1,j+2)+I*Q(j+1,i+3) for j in range(n)] for i in range(n)])
    T=simpl(s.eye(n)+C*C.H);Qm=simpl(S*T*S.H);Gam=simpl(S*T)
    e=s.eye(n)[:,0];v=S.H*e
    a=S[0,0];d=s.expand(1-abs(a)**2)
    R={(0,0):s.eye(n),(1,0):e*v.H,(0,1):v*e.H}
    TR={k:T*M for k,M in R.items()}
    powr={(0,0):s.eye(n)}
    mT=[];mQ=[]
    for k in range(1,4):
        mT.append(simpl(T**k)[0,0]);mQ.append(simpl(Qm**k)[0,0])
    t,t2,t3=mT;S1,s2,s3=mQ;gam=Gam[0,0];beta=simpl(Gam*T)[0,0]
    for k in range(1,5):
        powr=p_mul(powr,TR)
        actual=s.trace(p_eval(powr,a));base=s.trace(simpl(T**k))
        if k==1:rhs=base
        elif k==2:rhs=base+2*t*S1/d
        elif k==3:rhs=base+3*(t*s2+S1*t2)/d+6*t*S1*s.re(s.conjugate(a)*gam)/d**2
        else:rhs=base+4*(t*s3+t2*s2+S1*t3)/d+8*s.re(s.conjugate(a)*(gam*(S1*t2+t*s2)+t*S1*beta))/d**2+(1+abs(a)**2)*(2*t*t*S1*S1+4*t*S1*abs(gam)**2)/d**3+8*t*S1*s.re(s.conjugate(a)**2*gam**2)/d**3
        assert s.simplify(actual-rhs)==0,(n,k,actual,rhs)
    # Diagonal-square direct expansion K* T R T K including boundary q terms.
    K={(0,0):s.eye(n)[:,1:],(1,0):e*S[0,1:]}
    Kstar={(r,p):M.H for (p,r),M in K.items()}
    Tconst={(0,0):T}
    out=p_eval(p_mul(p_mul(p_mul(p_mul(Kstar,Tconst),R),Tconst),K),a)
    for j in range(1,n):
        b=S[0,j]
        rhs=(T**2)[j,j]+(abs(b)**2*t2+2*t*s.re(s.conjugate(b)*Gam[0,j]))/d+2*abs(b)**2*t*s.re(s.conjugate(a)*gam)/d**2
        assert s.simplify(out[j-1,j-1]-rhs)==0
print('TRACE060 exact nonzero-diagonal feedback trace powers 1..4 and diagonal-square checks in dimensions 2,3,4')

# Independent positive-composition compensation and reference recursion.
def comps(k,n):
    if n==1:
        if k>=1: yield (k,)
    else:
        for first in range(1,k-n+2):
            for rest in comps(k-first,n-1):yield (first,)+rest
count=0
for k in range(2,15):
    for q in range(1,k//2+1):
        n=2*q
        weighted=sum(2*(c[0]-1) for c in comps(k,n))
        whole=sum(1 for _ in comps(k,n))
        assert weighted+2*whole == Q(k,q)*whole
        count+=whole
X,z=s.symbols('X z')
mom={1:s.Integer(1)}
for k in range(2,10):
    P=sum(Q(k,q)*sum(s.prod(mom[i] for i in c) for c in comps(k,2*q)) for q in range(1,k//2+1))
    # Solve -x f'_k=-(k-1)f_k+P and f_k(1)=1 by polynomial coefficients.
    P=s.Poly(s.expand(P),X)
    f=sum(P.nth(j)*X**j/(k-1-j) for j in range(k-1))
    f=s.expand(f+(1-f.subs(X,1))*X**(k-1))
    mom[k]=f
    assert s.expand(-X*s.diff(f,X)+(k-1)*f-P.as_expr())==0
# Quadratic transform relation, independently extracted.
M=sum(v*z**k for k,v in mom.items())
poly=s.Poly(s.expand((1-X*z)*M**2-(1-(1-X)*z)*M+z),z)
assert all(s.simplify(poly.nth(k))==0 for k in range(10))
assert [mom[k].subs(X,0) for k in range(1,6)]==[1,2,6,22,90]
print('TRACE060 exact repaired composition count',count,'and moment transform through order 9')
# TRACE056 finite normalization control at explicit multiple-eigenvalue blocks:
# phase velocities are compression eigenvalues divided by m, not m^0.
m=4
H=s.Matrix([[2,I/5,Q(1,3),0],[-I/5,1,0,Q(1,7)],[Q(1,3),0,Q(1,2),I/8],[0,Q(1,7),-I/8,Q(1,2)]])
assert H.H==H and s.trace(H)==m
P=s.diag(1,1,0,0);Qc=s.eye(m)-P;B=H-s.eye(m)
pin=P*B*P+Qc*B*Qc
vel=[]
for block in (H[:2,:2],H[2:,2:]):
    for lam,mult in block.eigenvals().items():vel += [lam/m]*mult
assert s.simplify(sum((v-Q(1,m))**2 for v in vel)-s.trace(pin.H*pin)/m**2)==0
print('TRACE056 exact multiple-eigenvalue velocity/pinching normalization PASS')
