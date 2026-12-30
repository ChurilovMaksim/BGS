if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import itertools,json,random

def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def ma(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
I=((1,0),(0,1));Z=((0,0),(0,0))
def prod(xs):
    ans=I
    for A in xs:ans=mm(ans,A)
    return ans
def norm(A):return max(sum(abs(x) for x in row) for row in A)

rng=random.Random(925);mat_cases=0
for s in range(1,10):
    for _ in range(20):
        X=[tuple(tuple(rng.randint(-3,3) for _ in range(2)) for _ in range(2)) for i in range(s)]
        D=[tuple(tuple(F(rng.randint(-3,3),11) for _ in range(2)) for _ in range(2)) for i in range(s)]
        total=Z; bounds=F(0); d=max(map(norm,D))
        for bits in itertools.product((0,1),repeat=s):
            Y=[D[i] if b else X[i] for i,b in enumerate(bits)]
            product=prod(Y);total=ma(total,product)
            idx=[i for i,b in enumerate(bits) if b]
            cuts=[-1]+idx+[s]
            bound=d**len(idx)
            for x,y in zip(cuts,cuts[1:]):bound*=norm(prod(X[x+1:y]))
            assert norm(product)<=bound
            bounds+=bound
        target=prod([ma(x,d0) for x,d0 in zip(X,D)])
        assert total==target and norm(target)<=bounds
        mat_cases+=1

# Scalar ordered-defect recurrence agrees exactly with location expansion.
scalar_cases=0
for k in range(1,10):
    A=2**k;q=F(1,2);d=F(1,A)
    f=[min(F(1),A*q**s) for s in range(15)];g=[]
    for s in range(15):
        g.append(f[s]+d*sum(f[j]*g[s-j-1] for j in range(s)))
        exact=F(0)
        for bits in itertools.product((0,1),repeat=s):
            idx=[i for i,b in enumerate(bits) if b]
            cuts=[-1]+idx+[s]
            val=d**len(idx)
            for x,y in zip(cuts,cuts[1:]): val*=f[y-x-1]
            exact+=val
        assert exact==g[s]
        scalar_cases+=1

# Exact geometric F and perturbative denominator for a model rational half-expansion scale.
geometric_cases=0
for k in range(1,101):
    A=2**k;z=F(3,2);q=F(1,2);d=F(1,A)
    weighted=(z**(k+1)-1)/(z-1)+A*(z*q)**(k+1)/(1-z*q)
    assert weighted<=7*z**k
    if k>=12:
        rho=d*z*weighted
        assert rho<1
        assert weighted/(1-rho)>=weighted
    geometric_cases+=1
print(json.dumps({'status':'PASS','noncommuting_defect_expansions':mat_cases,'scalar_location_expansions':scalar_cases,'geometric_weighted_cases':geometric_cases},sort_keys=True))
