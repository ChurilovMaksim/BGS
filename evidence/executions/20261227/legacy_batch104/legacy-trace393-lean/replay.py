if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from random import Random
r=Random(393)
# Rectangular rational overlap matrices, including zero rows, not just doubly stochastic.
n=0
for _ in range(1200):
    m,k=r.randrange(1,9),r.randrange(1,9)
    p=[[F(r.randrange(12),r.randrange(1,9)) for j in range(k)] for i in range(m)]
    if _%3==0: p[0]=[F(0)]*k
    x=[F(r.randrange(-15,16),r.randrange(1,8)) for j in range(k)]
    row=list(map(sum,p)); col=[sum(p[i][j] for i in range(m)) for j in range(k)]
    b=[sum(p[i][j]*x[j] for j in range(k))/row[i] if row[i] else F(400) for i in range(m)]
    for i in range(m):
        assert sum(p[i][j]*x[j] for j in range(k))==row[i]*b[i]
        assert sum(p[i][j]*(b[i]**2+2*b[i]*(x[j]-b[i])) for j in range(k))==row[i]*b[i]**2
    assert sum(row[i]*b[i]**2 for i in range(m))<=sum(col[j]*x[j]**2 for j in range(k))
    n+=1
# Exact exponential-specialization checks using tilt integer * log(2); supports
# chosen so barycenters integral. No floating transcendental approximations.
for _ in range(700):
    center=r.randrange(-9,10); h=r.randrange(0,12); tilt=r.randrange(-5,6)
    w=F(r.randrange(1,9),r.randrange(1,9)); v=F(r.randrange(1,9),r.randrange(1,9))
    x=[center-h,center,center+h]; p=[w,v,w]; mass=sum(p)
    assert sum(a*b for a,b in zip(x,p))==mass*center
    assert mass*F(2)**(tilt*center)<=sum(wj*F(2)**(tilt*xj) for wj,xj in zip(p,x))
    delta=r.randrange(0,10); y=[z+r.randrange(-delta,delta+1) for z in x]
    Z=sum(wj*F(2)**(tilt*xj) for wj,xj in zip(p,x))
    M=sum(wj*F(2)**(tilt*yj) for wj,yj in zip(p,y))
    assert Z<=F(2)**(abs(tilt)*delta)*M
    assert M<=F(2)**(abs(tilt)*delta)*Z
    n+=1
# Counterexample: dropping barycenter or positivity makes Jensen false.
assert F(2)**3 > F(2)**1  # alleged mean 3, actual singleton mean 1
assert (-1)*F(2)**(-1)+3*F(2)**0-1*F(2)**1 < F(2)**0 # signed weights, unit mass, zero barycenter
print(f'{n} exact rational finite Jensen and scalar real partition cases PASS; 2 invalid-hypothesis guards PASS')
