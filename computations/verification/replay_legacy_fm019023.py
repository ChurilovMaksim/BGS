"""Independent exact finite checks; no source verifier imported."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from itertools import product
from fractions import Fraction as F
from collections import Counter
from math import factorial
import sympy as s

# D18: normalized indicator overlaps represented as exact squared magnitudes.
# Algebraic spectrum via characteristic polynomial of explicit symbolic overlap.
z=s.symbols('z')
for N in range(3,24,2):
    m=N-1
    R=[{(0,b)} for b in range(1,N)]+[{(a,b) for b in range(N)} for a in range(1,N)]
    C=[{(a,0)} for a in range(1,N)]+[{(a,b) for a in range(N)} for b in range(1,N)]
    # Similarity transform by square-root diagonal sizes avoids radicals.
    H=s.Matrix([[s.Rational(len(r&c),len(r)) for c in C] for r in R])
    expected=(z-1)*(z+s.Rational(1,N))*(z*z-s.Rational(1,N))**(m-1)
    assert s.expand(H.charpoly(z).as_expr()-expected)==0
print('D18 exact indicator overlap characteristic polynomials: 11 odd dimensions')
# D16 compression: for basis constant and delta, explicit cyclic weights
# sum cos²(pi*y/N)=N/2; use edge counts for cross term at origin.
for N in range(3,102,2):
    assert 2-F(4,N)>=F(1,2)*(1+F(1,N))
    assert F(1,32)*F(1,2)/(1+F(1,32))==F(1,66)
print('D16-D2 exact compression constants: 50 odd dimensions')
# D14 weighted discrete Hardy bound: exact positive domination of matrix coefficients.
for J in range(1,65):
    for ell in range(J):
        assert sum(2*4**j*2**(ell-j) for j in range(ell+1)) <=4*4**ell
print('D14 exact finite Hardy column sums: 2080')
# FM020 low-spectral count geometric ingredients on integer and half-integral grids.
count=0
for N in range(3,102,2):
 for half in (0,1):
    grid=[F(2*i+half,2) for i in range(-N//2,N//2+1) if -F(N,2)<=F(2*i+half,2)<F(N,2)]
    assert len(grid)==N
    for t in [F(k,4) for k in range(0,2*N+1)]:
        assert len([x for x in grid if 0<abs(x)<=t]) <=4*t
        count+=1
    for D in [F(k,4) for k in range(N+1)]:
        if half==0: assert len([x for x in grid if F(N,2)-abs(x)<=D])<=4*D
assert F(7,12)+F(9,50)+F(1,256)<F(4,5) # 1/sqrt3<7/12; sqrt2/8<9/50
assert F(1,3)<F(7,12)**2 and F(2,64)<F(9,50)**2
print('FM020 exact lattice counting checks',count)
# Gauss sum identity using cyclotomic ring Q[z]/(z^4+1), z=e(1/8).
# Compare full initial missing modular phase after cancellation, no floating roots.
def rootsum(exponents):
    ans=[0]*4
    for a in exponents:
        a%=8
        ans[a%4]+=1 if a<4 else -1
    return tuple(ans)
checks=0
for N in range(3,62,2):
 for j,k in product(range(N),repeat=2):
    t=j-3*k
    P=3*j*j-2*j*k+3*k*k
    assert rootsum([-3*N*r*r+2*t*r for r in range(4)])==rootsum([-3*N+3*N*t*t]*2)
    assert (P-3*t*t)%8==0
    checks+=1
print('four-branch exact Gauss phase tests',checks)
# Symbolic gluing identities and unique mixed Fourier mode separation.
x,y,r=s.symbols('x y r')
S=lambda x,y,r:-(3*x*x-2*x*(y+r)+3*(y+r)**2)/8
assert s.expand(S(x,y,r+4)-S(x,y,r)-(x-3*y-3*r-6))==0
assert s.expand(S(x+1,y,r)-S(x,y,r-3)-(-2*r-2*y+3))==0
assert s.expand(S(x,y+1,r)-S(x,y,r+1))==0
assert s.diff(S(x,y,r),x,y)==s.Rational(1,4)
freq={(4*k-3*l,l) for k in range(-9,10) for l in (-1,0,1)}
assert (25,1) in freq and (1,25) not in freq
assert [ (k,l) for k in range(-9,10) for l in (-1,0,1) if (4*k-3*l,l)==(25,1)]==[(7,1)]
print('phase gluing and Fourier uniqueness PASS')
# Exact cyclic/reversal combinatorics, weighted with rational symmetric magnitudes.
def rot(w):return {w[i:]+w[:i] for i in range(len(w))}
# orthogonal Householder U; rational signed weights (not actual-map quantitative evidence).
U=[[F(int(i==j))-F((i+1)*(j+1),7) for j in range(3)] for i in range(3)]
assert all(sum(U[i][k]*U[j][k] for k in range(3))==int(i==j) for i,j in product(range(3),repeat=2))
q=max(v*v for row in U for v in row)
for m in range(1,8):
    total=F(0); cyclic=F(0); reverse=F(0); trq=F(0)
    for w in product(range(3),repeat=m):
        a=F(1); b=F(1)
        for i,j in zip(w,w[1:]+w[:1]):a*=U[i][j];b*=U[j][i]
        total+=a*a; cyclic+=len(rot(w))*a*a
        reverse+=len(rot(w[::-1])-rot(w))*a*b
        trq+=a*b
    assert 0<=m*total-cyclic<=m*m*3*q**((m+1)//2) if m>=2 else m*total==cyclic
    if m>=2:assert abs(reverse-m*trq)<=2*m*m*3*q**(m//2)
print('FM021/022 cyclic and reverse-only checks m=1..7 with exact rational unitary')
# FM023 degree-16 filters and translated-flow remainder constants.
Z,W=s.symbols('Z W')
R=s.prod(1+Z*Z/s.Integer(k*k) for k in (2,5,6,7,8,9))
Pq=s.Poly(s.expand(Z*(Z-s.I)*R*(1+W*W)),Z,W)
Pp=s.Poly(s.expand(R*(1+Z*Z)*W*(W-s.I)),Z,W)
for P,selected,mag in [(Pq,(-1,0),s.Rational(4,3)),(Pp,(0,-1),2)]:
    assert sum(abs(c) for c in P.coeffs())==s.Rational(6409325,1143072)
    for i,j in product((0,1,-1,2,-2,5,-5,6,-6,7,-7,8,-8,9,-9),(-1,0,1)):
        ans=P.eval({Z:s.I*i,W:s.I*j})
        assert abs(ans)==(mag if (i,j)==selected else 0)
assert 6*2*2500000*factorial(17)*400**17 <10**55*6**16
assert 2*2500000*factorial(18)*400**18 <10**70
assert F(1,32)*(1-F(1,129))==F(4,129)
assert F(1,32)*F(32,129)==F(1,129)
assert -1+4*F(32,129)==-F(1,129)
assert 2+F(4,129)==F(262,129)
assert F(262,524)==F(1,2)
print('FM023 exact two-filter support, translated-flow constants and optimized exponents PASS')
# Exact marked cancellation for each chosen uniform link, include L=0.
Pn=s.Matrix([[s.Rational(v.numerator,v.denominator)**2 for v in row] for row in U])
J=s.ones(3)/3
lengths=[0,1,2]
marked=0
for L in product(lengths,repeat=3):
    for k in range(3):
        matrices=[Pn**l for l in L]
        matrices[k]=J
        total=0
        for a in __import__('itertools').permutations(range(3)):
            term=1
            for i in range(3):
                term*=sum(matrices[i][a[i],b]*U[b][a[(i+1)%3]]*U[b][a[(i-1)%3]] for b in range(3))
            total+=term
        assert total==0
        marked+=1
assert sum(U[i][0]*U[i][1] for i in (0,1))/3 == F(-6,49)
print('FM021 marked uniform-link exact checks',marked,'and masked obstruction PASS')
