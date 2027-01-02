import json, math, random, cmath
from fractions import Fraction as Q
rng=random.Random(42)
def check(b):
    if not b: raise RuntimeError('failed')
e=0.; count=0
for n in (1,3,7,31):
    for _ in range(12):
        a=rng.uniform(.05,3); z=rng.uniform(-2,2); theta=[rng.uniform(-math.pi,math.pi) for j in range(n)]
        def B(s,t):
            v=cmath.exp(1j*t/n); r=math.exp(-s/n)
            result=1
            for u in theta:
                x=v*cmath.exp(1j*u); result*= (r-x)/(1-r*x)
            return result
        error=abs(B(a,z+2j*a)-B(2*a,z+1j*a)/B(a,z))
        e=max(e,error); count+=1
check(e<1e-12)
# Finite symmetric conductances tested on deliberately irregular gaps.
maxdef=0.; esym=0.
for _ in range(24):
    n=21; alpha=rng.uniform(.1,2)
    x=[0.]
    for j in range(n): x.append(x[-1]+rng.uniform(.1,4))
    gaps=[x[j+1]-x[j] for j in range(n)]
    F=lambda t: 2*math.atan(t/alpha)
    D=[[F(x[j+1]-x[k+1])-F(x[j]-x[k]) for k in range(n)] for j in range(n)]
    fs=[math.atan(t) for t in gaps]
    lhs=sum(fs[j]*sum(D[j]) for j in range(n)); rhs=.5*sum(D[j][k]*(fs[j]-fs[k]) for j in range(n) for k in range(n))
    esym=max(esym,abs(lhs-rhs)); check(rhs>0)
    for j in range(n):
        maxdef=max(maxdef, sum(abs(D[j][k]) for k in range(n)))
        for k in range(n): check(D[j][k]*(gaps[j]-gaps[k])>=-1e-15)
check(esym<1e-12); check(maxdef<=4*math.pi)
# Direct finite symmetric product approximation to Euler product (tail retained as bound).
ee=0.
for a in (.1,.5,1.3,3.):
    for d in (.5,2.,2*math.pi,10.):
        k=30000
        finite=-math.log(3)+sum(math.log1p(a*a/(d*j)**2)-math.log1p(9*a*a/(d*j)**2) for j in range(1,k+1))
        exact=-math.log(3+4*math.sinh(math.pi*a/d)**2)
        err=finite-exact; check(-1e-10<=err<=8*a*a/(d*d*k)+1e-10); ee=max(ee,err)
print(json.dumps(dict(identity_count=count,max_identity_error=e,conductance_count=24,max_symmetry_error=esym,max_abs_conductance_sum=maxdef,product_count=16,max_product_log_tail=ee),sort_keys=True,indent=2))
