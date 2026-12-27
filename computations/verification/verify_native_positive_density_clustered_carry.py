#!/usr/bin/env python3
"""Exact arithmetic and finite Bloch/centered-carry controls only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
import random, math

def log_interval(x, n=100):
    x=F(x); s=(x-1)/(x+1); abs_s=abs(s)
    t=2*sum(s**(2*j+1)/F(2*j+1) for j in range(n))
    err=2*abs_s**(2*n+1)/((2*n+1)*(1-s*s))
    return t-err,t+err
l2,u2=log_interval(2); l3,u3=log_interval(3)
l8,u8=3*l2,3*u2; l81,u81=4*l3,4*u3
lexc,uexc=log_interval(F(100,42))
assert u2<F('.694') and u81<F('4.395') and l8>F('2.079')
assert lexc>F('.867')
# e < 11/4 by its series plus geometric tail.
esum=sum(F(1,math.factorial(j)) for j in range(10)); etail=F(11,10*math.factorial(10))
assert esum+etail<F(11,4)
assert F(11,4)**162<10**72
assert F(4,10**80)*10**72==F(4,10**8)
for n in range(3,35):
    N=41**n; J=N//25; R=2*(J+4)
    assert F(3,2)*(7*R+J)<N and 8*R<N
    assert F('.006')*N+F('1.415')*J<R
    assert F('1.415')**2>2 and (1+F('1.415'))* F('.415')**2<F('.42')
    assert 18*J-F(4,10**8)*N>F(71,100)*N
# Entropy, weighted block, cutoff, primitive excision margins.
rho=F(1,200)
for eps,D,logA,primitive in [
 (F('.12'),F(2),u81,True),(F('.70'),F(2),u2,True),
 (F('.30'),F(1,4),u81,False),(F('.19'),F(1,4),u81,True),
]:
    H=eps*logA+2*rho
    assert H+8*rho<(1-eps)*l8
    assert H/2<F('.71')/D
    if primitive: assert H<lexc
assert (F('.16')*u81+F('.01'))/2<F('.71')
assert F('.12')*u81+F('.01')+F('.04')<F('.88')*l8
print('PASS exact outward-rational Dyson, aperture, four density/entropy and polynomial-clock budgets')

# Exact cyclic centered binary-word lifts, and original-cut uncentered deck.
L=((3,-4),(-2,3)); A=((3,2),(4,3)); Id=((1,0),(0,1)); Jmat=((0,1),(-1,0))
def mul(M,v): return tuple(sum(F(M[i][j])*v[j] for j in range(2)) for i in range(2))
def mm(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def sm(n,v): return tuple(n*x for x in v)
assert mm(A,Jmat)==mm(Jmat,L)
count=0
for m in range(1,11):
    Lm=Id
    for _ in range(m): Lm=mm(Lm,L)
    M=tuple(tuple(Id[i][j]-Lm[i][j] for j in range(2)) for i in range(2))
    det=M[0][0]*M[1][1]-M[0][1]*M[1][0]
    inv=((F(M[1][1],det),F(-M[0][1],det)),(F(-M[1][0],det),F(M[0][0],det)))
    seen=set()
    for bits in product([0,1],repeat=m):
        n=[(b,-b) for b in bits]; rhs=(0,0)
        for v in n: rhs=add(mul(L,rhs),v)
        a0=mul(inv,rhs)
        assert a0 not in seen; seen.add(a0)
        a=a0; v0=sm(41,mul(Jmat,a0)); Av=v0
        for x in n:
            assert all(-F(1,2)<=z<F(1,2) for z in a)
            c=sub(sm(41,mul(Jmat,a)),Av)
            assert all(z.denominator==1 and z.numerator%41==0 for z in c)
            a=add(mul(L,a),x); Av=mul(A,Av)
        assert a==a0
        count+=1
assert count==2046
print('PASS 2046 exact all-schedule binary half-open labels and fixed-origin uncentered decks')

# Exact finite complete Fourier extraction example over (Z/4)^2; Gaussian
# integer real/imag sums stay exact well below 2^53.
roots=(1,1j,-1,-1j)
rng=random.Random(261227)
for _ in range(20):
    f={(x,y):complex(rng.randrange(-5,6),rng.randrange(-5,6)) for x,y in product(range(4),repeat=2)}
    # Scale normalized Fourier coefficients by |G|=16 to keep integers.
    hat={(a,b):sum(v*roots[(-a*x-b*y)%4] for (x,y),v in f.items()) for a,b in product(range(4),repeat=2)}
    sq=lambda z:int(z.real)**2+int(z.imag)**2
    assert sum(map(sq,hat.values()))==16*sum(map(sq,f.values()))
    S=rng.sample(list(hat),7)
    scale=10**6
    upper_scaled=sum(math.isqrt(sq(hat[a])*scale**2)+1 for a in S)
    assert upper_scaled**2<=len(S)*sum(map(sq,hat.values()))*scale**2
print('PASS 20 complete finite Bloch-group Parseval square-root-cardinality fixtures')
