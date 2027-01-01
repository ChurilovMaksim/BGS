if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations, combinations
from fractions import Fraction
from pathlib import Path
import hashlib, json
import sympy as sp
base=Path(__file__).resolve().parents[2]/'root_bott'
proof=base/'native_all_triangle_orientation_and_complete_spectral_projector_affine_rigidity.md'
expected='c88a27123b12a6b4a99ba41def7c26e84ef2370c87c94ef9c2b2f6c2b6a01c93'
assert hashlib.sha256(proof.read_bytes()).hexdigest()==expected
q=sp.Symbol('q'); aa=[1]+list(sp.symbols('a1:5')); AA=[0]+list(sp.symbols('A1:5'))
# Entire homogeneous c^4 asymmetric term independently computed from sparse
# monomials: degree drop exactly one; do not insert the claimed bracket.
def edge(i,j):
    arr=[]
    for r in range(5):
        for s in range(5-r):
            v=[0,0,0];v[i]=r;v[j]=s;w=aa[r]*aa[s]*q**(r*s)
            arr.append((r+s,tuple(v),0,w))
            if r:
                v[i]-=1;arr.append((r+s,tuple(v),1,-AA[r]*w))
    return arr

def orientation(order):
    out={}
    for entries in product(*(edge(i,j) for i,j in order)):
        if sum(v[0] for v in entries)!=4 or sum(v[2] for v in entries)!=1:continue
        powers=tuple(sum(v[1][k] for v in entries) for k in range(3));w=sp.prod(v[3] for v in entries)
        out[powers]=out.get(powers,0)+w
    return out
left=orientation(((0,1),(1,2),(2,0)));right=orientation(((1,0),(2,1),(0,2)))
terms={m:sp.factor(left.get(m,0)-right.get(m,0)) for m in set(left)|set(right)}
J=terms[(2,1,0)]
claim=(q-1)*(-AA[1]*aa[1]**4*q-AA[1]*aa[1]**2*aa[2]*q+AA[2]*aa[1]**2*aa[2]+AA[2]*aa[2]**2*(q**3+q**2+q+1)-AA[3]*aa[1]*aa[3]*(q*q+q+1))
assert sp.expand(J-claim)==0
# Exact orientation coefficients match ± Vandermonde (sign checked independently).
x,y,z=sp.symbols('x y z');delta=sp.Poly((x-y)*(y-z)*(z-x),x,y,z)
ratio=sp.factor(J/delta.coeff_monomial(x*x*y));assert all(sp.expand(v-ratio*delta.coeff_monomial(x**m[0]*y**m[1]*z**m[2]))==0 for m,v in terms.items())
# Direct corner kernel ratios in modular exponents at several literal tower levels.
corner=0
for n in (1,2,3,4,5):
    N=41**n;h=pow(2,-1,N)
    Q=lambda x,y:-(3*x*x-2*x*y+3*y*y)
    for r,s in product(range(13),repeat=2):
        x0=(h-1)%N;y0=h;xp=(x0-r)%N;yp=(y0+s)%N
        assert (Q(xp,yp)-Q(x0,y0)+4*(r+s)+3*(r*r+s*s)+2*r*s)%N==0;corner+=1

# Independent rational operations over F5(u), using coefficientwise modular
# arithmetic on numerator and denominator, reduction after each product.
u=sp.Symbol('u');P=lambda expr:sp.Poly(expr,u,modulus=5)
class K:
    def __init__(self,num,den=1):
        a=num if isinstance(num,sp.Poly) else P(num);b=den if isinstance(den,sp.Poly) else P(den)
        assert not b.is_zero
        g=sp.gcd(a,b);a=a.exquo(g);b=b.exquo(g);i=pow(int(b.LC())%5,-1,5)
        self.a=a.mul_ground(i);self.b=b.mul_ground(i)
    def __add__(self,o):
        if not isinstance(o,K):o=K(o)
        return K(self.a*o.b+self.b*o.a,self.b*o.b)
    __radd__=__add__
    def __neg__(self):return K(-self.a,self.b)
    def __sub__(self,o):return self+-o
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        if not isinstance(o,K):o=K(o)
        return K(self.a*o.a,self.b*o.b)
    __rmul__=__mul__
    def __truediv__(self,o):
        if not isinstance(o,K):o=K(o)
        assert not o.a.is_zero
        return K(self.a*o.b,self.b*o.a)
    def __rtruediv__(self,o):return K(o)/self
    def __pow__(self,p):
        return K(self.a**p,self.b**p) if p>=0 else K(self.b**(-p),self.a**(-p))
U=K(u);r5=lambda z:(z**7-1)**2*(z+1)**2/z**8
ar=[K(1)];Ar=[K(0)];qbar=U**(-2)
for r in range(1,4):
    ar.append(U**(-4*r-3*r*r)*sp.prod([1/(4*r5(U**(8*i))) for i in range(1,r+1)]))
    Ar.append(Ar[-1]+4*r5(U**(4+8*(r-1)))*(U**(4+8*(r-1))-U**(-4-8*(r-1))))
# Evaluate expanded *independent* sparse J terms using rational function substitution.
# sp.prod is ordinary multiplication; evaluate term exponent coordinates directly.
symbols=[q]+aa[1:4]+AA[1:4]; values=[qbar]+ar[1:]+Ar[1:]
cur=K(0)
for powers,co in sp.Poly(sp.expand(J),*symbols).terms():
    v=K(int(co))
    for value,expo in zip(values,powers):
        if expo:v=v*value**expo
    cur=cur+v
num=cur.a;den=cur.b
phi=P(sum(u**i for i in range(41)))
assert num.degree()==676 and den.degree()==922 and len(num.terms())==200 and sp.gcd(num,phi).degree()==0
assert pow(5,20,41)==1 and all(pow(5,i,41)!=1 for i in range(1,20)) and pow(5,20,41**2)!=1
assert sp.gcd(den,phi).degree()==0
out=dict(proof_sha256=expected,homogeneous_degree3_coefficients_checked=len(terms),corner_modular_controls=corner,numerator_degree=num.degree(),denominator_degree=den.degree(),numerator_nonzero_coefficients=len(num.terms()),numerator_phi41_gcd_degree=sp.gcd(num,phi).degree(),denominator_phi41_gcd_degree=sp.gcd(den,phi).degree(),numerator_coefficients_sha256=hashlib.sha256(json.dumps([int(v)%5 for v in num.all_coeffs()]).encode()).hexdigest(),valuation_margin='13/4 < 15/4',scope='independent exact sparse symbolic and residue control; physical gauge and spectral projector affine proof separate')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
