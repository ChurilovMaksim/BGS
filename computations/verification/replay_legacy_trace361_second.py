"""Independent finite guards for historical TRACE361. Not an all-N number-theory proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd

# Reconstruction directly from displayed raw Fourier trigonometric symbol.
def add(*terms):
    out=defaultdict(lambda:(F(0),F(0)))
    for z in terms:
        for k,(a,b) in z.items():
            x,y=out[k]; out[k]=(x+a,y+b)
    return {k:z for k,z in out.items() if z!=(0,0)}
def mul(A,B):
    out=defaultdict(lambda:(F(0),F(0)))
    for (a,b),(c,d) in A.items():
        for (e,f),(g,h) in B.items():
            x,y=out[a+e,b+f];out[a+e,b+f]=(x+c*g-d*h,y+c*h+d*g)
    return dict(out)
def scale(A,s): return {k:(s*x,s*y) for k,(x,y) in A.items()}
one={(0,0):(F(1),F(0))}
def cosine(k): return {(0,k):(F(1,2),F(0)),(0,-k):(F(1,2),F(0))}
sin={(0,1):(F(0),F(-1,2)),(0,-1):(F(0),F(1,2))}
p={(1,0):(F(-3,10),F(-2,5)),(-1,0):(F(-3,10),F(2,5))}
r=mul(add(one,scale(cosine(7),-1)),add(one,cosine(1)))
B=scale(add(cosine(7),scale(r,F(1,10)),scale(mul(r,sin),F(1,100)),scale(mul(r,p),F(1,100)),scale(one,F(-1,10))),4000)
assert len(B)==32
assert all(x.denominator==y.denominator==1 and B[-a,-b]==(x,-y) for (a,b),(x,y) in B.items())
assert sum(abs(x)+abs(y) for x,y in B.values())==4744
# Integer comparison at N=3 suffices for 4000*10^80 <= (10N)^(7N^2) thereafter:
assert 4000*10**80 < 30**63
# Finite smoke tests of all-n monotone elementary comparisons, not proof.
for n in range(3,302,2):
    k=10*n
    assert 5000**2<=k**6 and n*5000<=k**4
    assert 8*n<=k**n
    assert 2*n**3<=k**(n*n)
    assert 16*n*n*k<=k**4
    assert 1+6*n*n*k<=k**4
    assert 200*n**5<k**27
    assert 72*n*5000<k**27
    assert 2*n+7<=5*n and 2*n*n+5*n+2<=4*n*n
# Exact kernel and Egorov identity under all cyclotomic unit embeddings;
# sample ranges below repeat this algebra, not numerical matrices.
checks=0
for n in range(3,30,2):
    h=pow(2,-1,n); e=pow(8,-1,n)
    def M(x,y):return -e*(3*x*x-2*x*y+3*y*y)
    for x,y in product(range(n),repeat=2):
        for a,b in B:
            ap,bp=3*a+4*b,2*a+3*b
            assert (M(x,y-a)+b*(y-h*a)-M(x+ap,y)-bp*(x+h*ap))%n==0
            checks+=1
    # Galois unit Fourier matrix remains unitary by the geometric orthogonality.
    for u in range(1,n):
        if gcd(u,n)==1:
            assert len({u*pow(4,-1,n)*x%n for x in range(n)})==n
# Split coordinate and orbit structure at N=49.
n=49;rho=0
rho,= [x for x in range(3,n,7) if x*x%49==2]
gamma=(3+2*rho)%49; inv=pow(gamma,-1,n)
seen=set(); lengths=[]
for x in range(n):
    if x in seen:continue
    orbit=[];y=x
    while y not in orbit:
        orbit.append(y);y=inv*y%n
    assert y==x
    seen.update(orbit);lengths.append(len(orbit))
assert sorted(lengths)==[1,3,3,21,21]
assert pow(gamma,21,49)==1 and pow(gamma,7,49)!=1
# Character wild/tame: 7-adic log formula mod49, on the unit orbits.
def log7(x): return ((pow(x,6,49)-1)*pow(6,-1,49))%49
tame={pow(3,j,7):j%3 for j in range(6)}
# Multiply phase denominator 147 to avoid fractions.
phases={(3*ell*log7(inv)+49*h*tame[inv%7])%147 for ell in (4,6) for h in range(3)}
assert len(phases)==6
assert all(p%7==0 and p%49!=0 for p in phases)
for ell,h in product((4,6),range(3)):
    for x in range(1,n):
        if x%7:
            assert (3*ell*(log7(inv*x)-log7(x)-log7(inv)) +49*h*(tame[inv*x%7]-tame[x%7]-tame[inv%7]))%147==0
# Schur remainder and argument estimate, exact rational.
t=F(49,10**80);g=F(4,21)
assert 5*t<g/2
assert 40/g**2+16/g+60<10**4
assert 10**4*t<F(1,10**10)
assert 2*F(1,10**10)+4*22**2*t*t<F(1,10**8)
print('PASS:',len(B),'raw coefficients, L1=4744,',checks,'exact Egorov kernel phase tests, all 6 primitive doublets and exact Schur budgets.')
