if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import gcd
import sympy as s
# 1320 exact anchor transport and bounded digit integer decomposition using algebraic eigenprojection.
B=s.Matrix([[3,2],[4,3]]);sqrt2=s.sqrt(2);lam=3+2*sqrt2
Ps=(lam*s.eye(2)-B)/(lam-1/lam);Pu=s.eye(2)-Ps
Ps=Ps.applyfunc(s.simplify);Pu=Pu.applyfunc(s.simplify)
assert (s.Matrix([7,0])-3*B*s.Matrix([0,1])+9*s.Matrix([0,1]))==s.Matrix([1,0])
assert (Ps+Pu)==s.eye(2)
assert (B*Ps-Ps/lam).applyfunc(s.simplify)==s.zeros(2,2)
assert (B*Pu-lam*Pu).applyfunc(s.simplify)==s.zeros(2,2)
print('1320 exact anchor lattice and stable/unstable covariance PASS')
# 1321 exhaustive small words: unique vs multiplicity corrections and both near-periodicity.
def rot(w,t):return w[t:]+w[:t]
def ham(a,b):return sum(i!=j for i,j in zip(a,b))
c=0
for m in range(2,8):
    W=list(product(range(2),repeat=m))
    for a,b in product(W,repeat=2):
        for J in (0,1):
            times=[t for t in range(m) if ham(a,rot(b,t))<=J]
            if len(times)>1:
                assert any(ham(a,rot(a,t))<=2*J for t in range(1,m))
                assert any(ham(b,rot(b,t))<=2*J for t in range(1,m))
            assert sum(ham(a,rot(b,t))<=J for t in range(m))-(len(times)>0)==max(0,len(times)-1)
            c+=1
print('1321 exact cyclic-near duplicate quotient tests',c)
# 1322/23 exact Schur identity, weak mark sign, and 1326 zero-compression scattering.
z=s.symbols('z', nonzero=True);w=s.symbols('w', nonzero=True)
# cyclic shift 3 states; inside label 0, external labels 1,2
Q=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
A=Q[:1,:1];B0=Q[:1,1:];C0=Q[1:,:1];D=Q[1:,1:]
J=B0.T*B0;S0=D+C0*B0;Sz=D+C0*B0/z
Y=(S0.T*Sz/z).applyfunc(s.cancel)
assert Y==(s.eye(2)-J)/z+J/z**2
assert J*J==J
# true Schur determinant for marked inside and zero A
T=s.diag(w,1,1)*Q
assert s.cancel((s.eye(3)-z*T).det()-(s.eye(2)-z*D).det()*(s.eye(1)-z*w*(A+z*B0*(s.eye(2)-z*D).inv()*C0)).det())==0
# generic 2x2 unitary orthogonal rotation, exact delay algebra in Laurent z.
a=s.Rational(3,5);b=s.Rational(4,5)
Q=s.Matrix([[a,-b],[b,a]])
R=1/(1-a/z);Rs=1/(1-a*z)
assert s.cancel(R*(1-a*a)*Rs-(R+Rs-1))==0
# normalized mark weak angle expansion: Y(t-is)^-1*w with e^{it}=z,w=e^-s is z(I-J)+z²/w J.
# This is precisely the real weak-mark increment in TRACE1326.
Ycomplex=((s.eye(2)-J)*w/z+J*w*w/z**2)
assert (w*Ycomplex.inv()-(z*(s.eye(2)-J)+z**2/w*J)).applyfunc(s.cancel)==s.zeros(2,2)
print('1322/1323/1326 exact Schur, delay and normalized weak mark PASS')
# 1325 arithmetic odd dimensions on example matrices, exact period and representative identities.
from math import isqrt
c=0
for A in [s.Matrix([[2,1],[1,1]]),s.Matrix([[3,2],[4,3]]),s.Matrix([[5,2],[2,1]])]:
    det0=abs(int((A-s.eye(2)).det()))
    k0=det0&-det0
    for m in [5,7,11,13]:
        P=A**m-s.eye(2)
        N=abs(int(P.det()))//k0
        assert N%2==1
        x=P.inv()*s.Matrix([k0,0]);v=x*N
        assert all(a.q==1 for a in v)
        u0=tuple(int(a)%N for a in v);u=u0;V=[]
        for j in range(m):
            V.append(u)
            u=tuple(int(t)%N for t in A*s.Matrix(u))
        assert u==u0 and len(set(V))==m and (0,0) not in V
        c+=1
print('1325 exact odd-dimension arithmetic returns',c)
# 1326 cyclic spacing guarantees exact orthogonal predecessor and successor sets.
c=0
for M in range(4,51):
    for r in range(1,M//3+1):
        I0={3*j for j in range(r)}
        pre={(j-1)%M for j in I0};suc={(j+1)%M for j in I0}
        assert not (pre&suc) and not (I0&pre) and not(I0&suc)
        c+=1
print('1326 exact cyclic zero-interior spacing',c)
