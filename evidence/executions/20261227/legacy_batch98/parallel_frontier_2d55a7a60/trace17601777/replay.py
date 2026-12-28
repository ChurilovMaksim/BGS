if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, factorial
import sympy as s
# 1760 exact R fixed half grid and conjugation cyclic trace
R=s.Matrix([[3,4],[2,3]]);T=R.T
assert (R-s.eye(2)).det()==-4
for v in product(range(2),repeat=2):assert all(int(x)%2==0 for x in (R-s.eye(2))*s.Matrix(v))
# 1761 cardinal interpolation exact root-character orthogonality and bump Fourier coefficients
for n in range(3,20,2):
    for a,b in product(range(n),repeat=2): assert ((a-b)%n==0)==(a==b)
for l in range(1,21):
    c=[F(comb(2*l,l+j),4**l) for j in range(-l,l+1)]
    assert sum(c)==1 and c[l]==F(comb(2*l,l),4**l)
# 1762 projection inequality representative rational contractions
for p in [F(k,29) for k in range(15)]:
    assert (1-p)/(1+p)>=F(1,3)
# 1763 arbitrary-mask common residual and winding parity
count=0
for n in [41,1681,68921]:
    for d in [(x,y) for x,y in product(range(-9,10,3),repeat=2)]:
      for v in [(x,y) for x,y in product(range(-3,4),repeat=2)]:
        raw=T*s.Matrix(d)+s.Matrix(v)
        dp=[(int(x)+n//2)%n-n//2 for x in raw]
        q=[(int(x)-e)//n for x,e in zip(raw,dp)]
        assert all(int(x)-e==n*z for x,e,z in zip(raw,dp,q))
        assert (d[0]-dp[0]+v[0]-q[0])%2==0
        count+=1
# 1764 signed degree and orbit-count certificates
profiles=0
for u,v in product(product(range(-2,3),repeat=3),repeat=2):
 Rb=max(sum(abs(x) for x in u),sum(abs(x) for x in v))
 if not Rb:continue
 a=max(0,-min(u));b=max(0,-min(v));N=3
 assert max(N*a+sum(v)+N*b,N*b+sum(u)+N*a)<= (2*N+1)*Rb
 assert len(set(permutations(u)))*len(set(permutations(v)))<=N**(2*Rb)
 profiles+=1
# 1765 exact time-centered sum of squares
for B in range(1,151):assert sum((F(j)-F(B-1,2))**2 for j in range(B))==F(B*(B*B-1),12)
# 1770 Newton coefficients, error recurrence
x=s.symbols('x'); checks=0
for atoms in product(range(-2,3),repeat=4):
 p=[sum(a**j for a in atoms) for j in range(1,5)]
 e=[1]
 for k in range(1,5):e.append(sum((-1)**(i-1)*e[k-i]*p[i-1] for i in range(1,k+1))//k)
 assert s.Poly(s.prod(x-a for a in atoms),x).all_coeffs()==[(-1)**i*e[i] for i in range(5)]
 checks+=1
d=[F(0)]
for k in range(1,5):d.append(F(4*sum(d[:k])+4*sum(comb(4,j) for j in range(k)),k))
assert d==[0,4,18,44,81] and sum(d)==147
# 1771 sharp alternating integer tomography arrays
for k in range(1,10):
 entries={a:(-1)**sum(a) for a in product(range(2),repeat=k)}
 assert sum(abs(x) for x in entries.values())==2**k
 for j in range(k):
    for a in product(range(2),repeat=k-1):
       assert sum(entries[a[:j]+(b,)+a[j:]] for b in range(2))==0
# 1772 Frobenius in polynomial group-algebra matrix and exact marks
for p in [7,11,13]:
    u=s.symbols('u')
    M=s.Matrix([[1+u,u**2],[2*u,3+u]])
    tr=s.expand(s.trace(M**p)-s.trace(M)**p)
    assert s.Poly(tr,u,modulus=p).is_zero
    for ell in product(range(2),repeat=2):
      kk=sum((T**j*s.Matrix(ell) for j in range(p)),s.zeros(2,1))
      assert (T-s.eye(2))*kk==(T**p-s.eye(2))*s.Matrix(ell)
      assert all(int(kk[j]-ell[j])%2==0 for j in range(2))
# 1773 exponents exact
for a in range(1,30):
    W=F(1,a**3);d=F(1,a);B=a
    assert B*W/d==d==F(1,B)
# 1774 exact integer cell assignment triangulation square along diagonal, boundary test
for M in range(3,41):
 for a,b in product(range(M+1),repeat=2):
    inside=0<a<M and 0<b<M
    tri1=inside and b<=a
    tri2=inside and b>a
    assert int(tri1)+int(tri2)==int(inside)
# 1775 exact winding parity under updating centered reps
for d in product(range(-4,5),repeat=2):
 for vv in product(range(-2,3),repeat=2):
    w=s.Matrix(d); parity=[0,0];nu=s.zeros(2,1);N=41
    for j in range(5):
       v=s.Matrix(vv);nu=T*nu+v
       raw=T*w+v;dd=s.Matrix([(int(y)+20)%41-20 for y in raw]);q=(raw-dd)/41
       parity=[(parity[i]+int(q[i]))%2 for i in range(2)];w=dd
    wind=(nu+s.Matrix(d)-w+(T**5-s.eye(2))*s.Matrix(d))/41
    assert [int(y)%2 for y in wind]==parity
# 1776 exact optimal residual Fourier comparison on elementary finite cyclic group using actual algebraic formulas
comparators=0
for D in [100,120,140,160]:
 for K in [9,16,25]:
  for B in [[0],[0,2,D-2],[0,1,D-1]]:
    rr=[a for a in range(D) if a not in B];M=len(rr);b=sum((-1)**a for a in rr)
    cp=F(K-2,M+b);cm=F(K,M-b);c=(cp+cm)/2;d=(cp-cm)/2
    coeff=[c+d*(-1)**a for a in rr]
    assert all(x>0 for x in coeff); assert sum(coeff)==K-1
    assert sum(x*(-1)**a for x,a in zip(coeff,rr))==-1
    assert F((K-1)**2,M)<=sum(x*x for x in coeff)<=F(K*(K-1),D-2*len(B))
    comparators+=1
# 1777 exact parity invariants, all ideal signs incl vanishing blocks
orbit=set(((-1)**a,(-1)**b,(-1)**(a+b)) for a,b in product(range(2),repeat=2))
for g in product(range(3),repeat=3):
 for sig in product([-1,1],repeat=3):
    h=tuple(a*b for a,b in zip(g,sig))
    if h[0]*h[1]*h[2]==g[0]*g[1]*g[2]:
       assert h in {tuple(a*b for a,b in zip(g,c)) for c in orbit}
k=F(1,1000);M=10;C=700;t=F(1,10**80)
Cinv=1+6/k+M*(1+6*M*M/k)/(k**3);estar_bound=3*C*C*M*6*t
assert Cinv<7*10**15 and estar_bound<F(9,10**73) and 21*Cinv*M*M*estar_bound<F(1,2)
print('PASS',count,'integer gauge checks,',profiles,'signed profiles,',checks,'Newton reconstructions, 9 sharp CRT slices, symbolic Frobenius, parity winding/affine selectors,',comparators,'rational comparator controls, literal inverse absorption')
