"""Independent exact constituents (not proof of analytic asymptotics or source completion)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != "__main__":
    raise RuntimeError("Run this independent verifier as a script.")
from itertools import product
from fractions import Fraction as F
from math import comb,factorial
import sympy as s

# FM028 exact ordinary Weyl phase congruence for all centered integer labels and wrapped j.
checks=0
for N in range(3,32,2):
    h=(N+1)//2
    for a,b,j in product(range(-(N//2),N//2+1),range(-(N//2),N//2+1),range(N)):
        raw=F(a*b,2)+F(b*(j+h*a),N)
        ordinary=F(b*j,N)+F(b*a,2*N)
        assert (raw-ordinary).denominator==1
        checks+=1
print('FM028 exact odd-N Weyl midpoint phases',checks)

# FM029 derivative representation: direct formal polynomial matrix multiplication
x=s.symbols('x')
S=((3,4),(2,3));Si=((3,-4),(-2,3));T=((1,0),(x,1));Ti=((1,0),(-x,1))
def mm(A,B):
    return tuple(tuple(s.expand(sum(A[i][k]*B[k][j] for k in range(2))) for j in range(2)) for i in range(2))
def tr(A): return s.expand(A[0][0]+A[1][1])
def matpow(A,n):
    result=((1,0),(0,1))
    for _ in range(abs(n)):result=mm(result,A)
    return result
powers={a:matpow(S if a>0 else Si,a) for a in (-3,-2,-1,1,2,3)}
words=0
for k in range(1,4):
    for a in product((-2,-1,1,2),repeat=k):
        for b in product((-1,1),repeat=k):
            W=((1,0),(0,1))
            for ai,bi in zip(a,b):W=mm(mm(W,powers[ai]),((1,0),(bi*x,1)))
            p=s.Poly(tr(W),x)
            assert p.degree()==k
            assert p.LC()==__import__('math').prod(bi*powers[ai][0][1] for ai,bi in zip(a,b))
            words+=1
assert ((312+15288)**2+(15288+749112)**2)//4==146137680000
assert 146137680000<10**12
print('FM029 exact alternating derivative trace polynomials',words,'and outlier constants')
# FM030 direct determinants in scalar and nonnormal block dimensions k=1,2.
I=s.I
Q=s.Rational
U=s.Matrix([[Q(int(i==j))-Q((i+1)*(j+1),7) for j in range(3)] for i in range(3)])
assert U*U.H==s.eye(3)
for k in (1,2):
    Uk=s.kronecker_product(U,s.eye(k))
    if k==1: blocks=[s.Matrix([[Q(1,4)+I/5]]),s.Matrix([[-Q(1,3)]]),s.Matrix([[Q(1,12)-I/5]])]
    else:
        W=s.Matrix([[Q(1,5),I/7],[0,Q(1,8)]])
        V=s.Matrix([[0,-Q(1,9)],[Q(1,12),0]])
        blocks=[W,V,-W-V]
    assert sum(blocks,s.zeros(k))==s.zeros(k)
    Z=s.diag(*blocks); A=Uk*Z*Uk.H*Z.H
    D=s.eye(3*k)-Z*Z.H; E=s.eye(3*k)-Z.H*Z
    B=Uk*Z-Z*Uk
    # exp(2S)=det(I+GG*) with G=D^-1/2 B E^-1/2:
    assert s.simplify((s.det(s.eye(3*k)-A)*s.conjugate(s.det(s.eye(3*k)-A)))/(s.det(D)**2)-s.det(D+B*E.inv()*B.H)/s.det(D))==0
print('FM030 exact determinant/Cartan identity scalar and nonnormal centered blocks')
# Real absorption polynomial and complex counterexample
a,r,t=s.symbols('a r t',real=True)
lam=r+I*t
lhs=s.expand(4*(1-a*lam)*(1-a*s.conjugate(lam))-(1+a)**2*(1-lam)*(1-s.conjugate(lam)))
rhs=(1-a)*((1+3*a)*(1-r*r-t*t)+2*(1-a)*(1+r))
assert s.expand(lhs-rhs)==0
assert abs(1-(I/2)*(-3*I/4))==Q(5,8) and Q(3,4)*abs(1+3*I/4)==Q(15,16)
print('FM030 exact absorption identity and complex-alpha falsifier')
# FM031 odd-N vertex counts and coarea/gauge determinants with exact centered cases.
vertices=0
for N in range(1,30,2):
    # At most one interior coordinate, sum zero forces equal counts of ±1 and last 0.
    for plus in range(N):
        minus=N-1-plus
        if abs(plus-minus)<=1:
            assert plus==minus and (N-1)+(-plus+minus)**2==N-1
            vertices+=1
cases=[
 [Q(1,3),-Q(1,6)+I/5,-Q(1,6)-I/5],
 [1,-Q(1,2)+I/4,-Q(1,2)-I/4],
 [1,-Q(3,5)+4*I/5,-Q(2,5)-4*I/5],
 [1,-Q(1,2)+I*s.sqrt(3)/2,-Q(1,2)-I*s.sqrt(3)/2]]
for k,Y in enumerate(cases):
    Y=[s.sympify(z) for z in Y];assert s.simplify(sum(Y))==0
    A=(3-k)*s.eye(2)
    for y in Y[:k]:
        tang=s.Matrix([-s.im(y),s.re(y)])
        A+=tang*tang.T
    assert s.simplify(A.det()-((6-k)**2-abs(sum(y*y for y in Y[:k]))**2)/4)==0
    delta=9-abs(sum(y*y for y in Y))**2
    assert s.simplify(delta>=5)==True
    # Direct quotient rule in independent real parameter directions h=1,i,
    # keeping original z fixed at its exact Möbius image.
    P0=Q(1,5)+I/7
    Z=[s.expand_complex((P0+y)/(1+s.conjugate(P0)*y)).simplify() for y in Y]
    cols=[]
    for h0 in (1,I):
        val=sum((-h0*(1-s.conjugate(P0)*z)+(z-P0)*s.conjugate(h0)*z)/(1-s.conjugate(P0)*z)**2 for z in Z)
        val=s.expand_complex(val).simplify()
        cols.append(s.Matrix([s.re(val),s.im(val)]))
    J=s.Matrix.hstack(*cols)
    assert s.simplify(J.det()-delta/(1-abs(P0)**2)**2)==0
print('FM031 exact odd vertex cases',vertices,'and coarea/gauge maps in all 4 N=3 strata')
# Cap exponent and count constants are exact combinatorial checks.
for N in range(3,60,2):
    m=(N+1)//2
    assert (m-1)-m*(1-F(2,N+2))==-F(1,N+2)
    for k in range(N+1):
        js=range(max(0,m-N+k),min(k,m)+1)
        assert sum(comb(k,j)*comb(N-k,m-j) for j in js)==comb(N,m)
        assert min(N-j for j in js)==N-min(k,m)>=m-1
        assert all((2*4**(m-1) if j==0 else 4**(m-j))<=2*4**(m-1) for j in js)
print('FM031 exact cap geometry constants / sector exponent/count PASS')
