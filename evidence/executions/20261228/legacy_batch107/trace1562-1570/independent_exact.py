"""Independent small algebra fixtures, not a native high-dimensional replay."""
if not __debug__:
    raise RuntimeError("Use assertions enabled")
from fractions import Fraction as F
import itertools
import sympy as s
# Distinct fixture for resultant: rational orthogonal product of planar rotations.
R=s.Matrix([[F(3,5),-F(4,5),0],[F(4,5),F(3,5),0],[0,0,1]])*s.Matrix([[1,0,0],[0,F(5,13),-F(12,13)],[0,F(12,13),F(5,13)]])
z=s.symbols('z')
p=R.charpoly(z).as_expr(); C=R[1:,1:]; q=C.charpoly(z).as_expr()
assert R.T*R==s.eye(3)
assert abs(s.resultant(p,q,z))== (s.eye(4)-s.kronecker_product(C,C)).det()
assert s.resultant(p,q,z)!=0
print("independent cyclic resultant",abs(s.resultant(p,q,z)))
# Independent exact two-port Jacobian: real matrix at real radial carrier;
# arg F derivative is Im(F'/F). Differentiation of resolvent and port compression.
A=s.diag(-3,1,4); r=F(1,7)
def derivative(U,AA,i):
    G=(s.eye(U.rows)-r*U).inv()
    val=1-1/G[i,i]
    assert val!=0
    ds=(G*AA*(G-s.eye(U.rows)))[i,i]/G[i,i]**2/val
    dt=(G*(G-s.eye(U.rows)))[i,i]/G[i,i]**2/val
    return ds,dt
a,b=derivative(R,A,0); c,d=derivative(C,A[1:,1:],0)
J=a*d-b*c
assert J!=0
print("independent port Jacobian",J)
# Independent exact Parry endpoint sum for primitive nonregular 0/1 adjacency.
M=s.Matrix([[1,1,1],[1,0,0],[0,1,1]]); rr=[2,1,1]
assert M*s.Matrix(rr)==2*s.Matrix(rr)
P=[[F(int(M[i,j])*rr[j],2*rr[i]) for j in range(3)] for i in range(3)]
pi_s=s.Matrix(P).T-s.eye(3); p0=pi_s.nullspace()[0]; pi=[F(x/sum(p0)) for x in p0]
assert sum(pi)==1
cases=0
for v in range(2,6):
    words=[w for w in itertools.product(range(3),repeat=v-1) if all(M[i,j] for i,j in zip(w,w[1:]))]
    def prob(w):
        x=pi[w[0]]
        for i,j in zip(w,w[1:]): x*=P[i][j]
        return x
    cstar=sum(pi[i]/rr[i] for i in range(3))*sum(rr)
    for t in range(v+1,v+4):
        C=sum(prob(w)*F(rr[q[-1]],rr[w[-1]])/2**t for w in words for q in words)
        assert C==cstar*F(2)**(v-2-t);cases+=1
print("independent Parry endpoint cases",cases)
# finite calibration rational, no claim of native source replay.
N=41**33
S=sum(F(41-2*k,5*k)*(1-F(717,20000)*k*k)**2 for k in range(1,6))
assert S-F(6,5)-F(2,5*N)>F(101,10)
print("finite calibration",S)
# Gram multiplicity spectrum (exact).
for N in range(3,43):
    z=s.Rational(1,N)
    Q=s.Matrix([[1,0,z,z],[0,1,z,z],[z,z,1,0],[z,z,0,1]])
    assert Q.eigenvals()=={s.Integer(1):2,1-2*z:1,1+2*z:1}
print("40 exact Gram spectrum guards")
# zero mode integral
t=s.symbols('t', real=True)
assert s.integrate(t*t*s.sin(t),(t,0,s.pi/2))==s.pi-2
print("zero mode integral exact pi-2")
