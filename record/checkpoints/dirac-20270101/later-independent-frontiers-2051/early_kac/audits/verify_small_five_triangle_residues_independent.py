if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import combinations
from pathlib import Path
import hashlib, json, sympy as sp
base=Path(__file__).resolve().parents[2]/'root_bott'
proof=base/'native_triangle_orientation_remaining_5_primary_families.md'
sha='cd8c8e20b81c7930e07ee91bfb478343df3e2528b4a186283c68350dab827d6f';assert hashlib.sha256(proof.read_bytes()).hexdigest()==sha
# Independent sparse Laurent coefficient over F5, after explicitly clearing all b's.
class L(dict):
    def __init__(self,x=0):
        if isinstance(x,dict):super().__init__({int(k):int(v)%5 for k,v in x.items() if int(v)%5})
        else:super().__init__({0:int(x)%5} if int(x)%5 else {})
    def __add__(self,o):
        if not isinstance(o,L):o=L(o)
        z=dict(self)
        for k,v in o.items():z[k]=z.get(k,0)+v
        return L(z)
    __radd__=__add__
    def __neg__(self):return L({k:-v for k,v in self.items()})
    def __sub__(self,o):return self+-o
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        if not isinstance(o,L):o=L(o)
        z={}
        for k,v in self.items():
            for i,j in o.items():z[k+i]=z.get(k+i,0)+v*j
        return L(z)
    __rmul__=__mul__
    def __pow__(self,p):
        if p<0:
            assert len(self)==1;k,v=next(iter(self.items()));return L({k*p:pow(v,p,5)})
        q=L(1)
        for _ in range(p):q=q*self
        return q
u=L({1:1});r5=lambda z:(z**7-1)**2*(z+1)**2*z**(-8)
b=[None]+[4*r5(u**(8*i)) for i in range(1,4)];e=[None]+[u**(-4*i-3*i*i) for i in range(1,4)];A=[L(0)]
for j in range(3):
    z=u**(4+8*j);A.append(A[-1]+4*r5(z)*(z-z**-1))
q=u**(-2)
P=(q-1)*(-A[1]*e[1]**4*b[2]**2*b[3]*q -A[1]*e[1]**2*e[2]*b[1]*b[2]*b[3]*q + A[2]*e[1]**2*e[2]*b[1]*b[2]*b[3] + A[2]*e[2]**2*b[1]**2*b[3]*(q**3+q**2+q+1)-A[3]*e[1]*e[3]*b[1]**2*b[2]*(q**2+q+1))
lo=min(P);hi=max(P);x=sp.Symbol('x');p=sp.Poly(sum(v*x**(k-lo) for k,v in P.items()),x,modulus=5)
def mult(pr):
    f=p;m=0
    while f.rem(pr).is_zero:f=f.exquo(pr);m+=1
    return m
m1=mult(sp.Poly(x-1,x,modulus=5));m3=mult(sp.Poly(x*x+x+1,x,modulus=5))
assert m1==11 and m3==2
print('independent exact sparse Laurent min max multiplicities',lo,hi,m1,m3,flush=True)
# Actual N=5 physical finite prime. Direct position Jacobi and kernel from defining formula.
pmod=12421;assert all(pmod%d for d in range(2,int(pmod**.5)+1))
I=11190;Z=1953;N=5;assert I*I%pmod==pmod-1 and pow(Z,N,pmod)==1 and Z!=1
iv=lambda x:pow(int(x)%pmod,-1,pmod)
rr=lambda z:-(pow(z,7,pmod)-1)**2*(z+1)**2*iv(4*pow(z,8,pmod))%pmod
cos7=lambda z:(pow(z,7,pmod)+pow(z,-7,pmod))*iv(2)%pmod
sin1=lambda z:(z-pow(z,-1,pmod))*iv(2*I)%pmod
h=pow(2,-1,N);xx=[(h+j)%N for j in range(N)]
d=[(1000*cos7(pow(Z,x,pmod))+100*rr(pow(Z,x,pmod))+10*rr(pow(Z,x,pmod))*sin1(pow(Z,x,pmod))-100)%pmod for x in xx]
bu=[(-3-4*I)*rr(pow(Z,j+1,pmod))%pmod for j in range(N-1)];bl=[(-3+4*I)*rr(pow(Z,j+1,pmod))%pmod for j in range(N-1)]
assert all(bu) and all(bl)
xi=pow(Z,pow(8,-1,N),pmod);M=[[pow(xi,-(3*x*x-2*x*y+3*y*y),pmod) for y in xx] for x in xx]
def chi(t):
    p0,p1=1,(t-d[0])%pmod
    for j in range(1,N):p0,p1=p1,((t-d[j])*p1-bu[j-1]*bl[j-1]*p0)%pmod
    return p1
roots=[t for t in range(pmod) if chi(t)==0];assert set(roots)=={10018,9975,8528,5046,3696}
roots=[10018,9975,8528,5046,3696]
# Direct right+left recurrences normalized at the first site; independently
# verify full eigenvector equations. Normalizations need not match author.
def vec(t,upper,lower):
    v=[1]
    for j in range(N-1):v.append(((t-d[j])*v[j]-(lower[j-1]*v[j-1] if j else 0))*iv(upper[j])%pmod)
    assert ((t-d[-1])*v[-1]-lower[-1]*v[-2])%pmod==0
    return v
Vs=[vec(t,bu,bl) for t in roots];Ls=[vec(t,bl,bu) for t in roots]
B=[[sum(Ls[i][x]*M[x][y]*Vs[j][y] for x in range(N) for y in range(N))%pmod for j in range(N)] for i in range(N)]
tri=[]
for i,j,k in combinations(range(N),3):
    v=(B[i][j]*B[j][k]*B[k][i]-B[i][k]*B[k][j]*B[j][i])%pmod
    assert v;tri.append(v)
pairings=[sum(x*y for x,y in zip(Ls[i],Vs[i]))%pmod for i in range(N)];assert all(pairings)
# Convert independent first-site LEFT normalization into the author's last-site
# convention only after all ten independently normalized triangle differences pass.
tri_last=[v*iv(Ls[i][-1]*Ls[j][-1]*Ls[k][-1])%pmod for v,(i,j,k) in zip(tri,combinations(range(N),3))]
assert tri_last==[6143,6757,11966,9020,3278,1299,10507,11518,11223,11048]
print('independent N5 triangles',tri,flush=True)
# Explicit rational worst-case margin over many a.
from fractions import Fraction as F
margins=0
for a in range(2,50):
 eta=F(1,4*5**(a-1));lead=F(13,4)-3*eta
 assert 11*eta<1 and F(15,4)-10*eta>lead and F(18,4)-20*eta>lead;margins+=1
for a in range(1,50):
 eta=F(1,4*5**(a-1));assert 2*eta<1 and 4-2*eta>F(13,4) and F(18,4)-4*eta>F(13,4);margins+=1
out=dict(proof_sha256=sha,exact_valuation_margin_controls=margins,N5_pairings=pairings,N5_author_normalization_verified=tri_last,laurent_min_exponent=lo,laurent_max_exponent=hi,cleared_polynomial_degree=p.degree(),multiplicity_u1=m1,multiplicity_phi3=m3,N5_prime=pmod,N5_roots=roots,N5_independent_normalization_triangle_differences=tri,scope='independent Laurent coefficient clearing, multiplicity and exact finite prime physical Jacobi/metaplectic witness; final proof hash bound')
Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n');print(json.dumps(out,sort_keys=True))
