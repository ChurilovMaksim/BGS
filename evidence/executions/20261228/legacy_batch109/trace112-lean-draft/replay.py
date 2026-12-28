if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from random import Random
from fractions import Fraction as F
r=Random(112)
def multiply(A,B):
    n=len(A);return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)]for i in range(n)]
def eye(n):return [[F(i==j) for j in range(n)]for i in range(n)]
def power(A,m):
    z=eye(len(A))
    for _ in range(m):z=multiply(z,A)
    return z
def reweight(A,w):return [[A[i][j]*w[i]/w[j] for j in range(len(A))]for i in range(len(A))]
def sub(A,B):return [[a-b for a,b in zip(ra,rb)]for ra,rb in zip(A,B)]
def ideal(A):return sum(abs(a) for row in A for a in row)
def op(A):return max(max(map(lambda row:sum(map(abs,row)), A)),max(sum(abs(A[i][j]) for i in range(len(A))) for j in range(len(A))))
def scale(A,c):return [[a*c for a in row]for row in A]
ncheck=0;noncomm=0
for _ in range(440):
    n=r.randrange(1,6);m=r.randrange(1,9)
    A=[[F(r.randrange(-5,6),r.randrange(1,8)) for j in range(n)]for i in range(n)]
    B=[[F(r.randrange(-5,6),r.randrange(1,8)) for j in range(n)]for i in range(n)]
    w=[F(r.choice([-10000,-5,-1,1,3,99999]),r.randrange(1,8)) for j in range(n)]
    assert reweight(multiply(A,B),w)==multiply(reweight(A,w),reweight(B,w))
    assert reweight(power(A,m),w)==power(reweight(A,w),m)
    assert all(power(reweight(A,w),m)[i][i]==power(A,m)[i][i] for i in range(n))
    theta=F(r.randrange(0,20),20)
    A=scale(A,theta/max(F(1),op(A)));B=scale(B,theta/max(F(1),op(B)))
    eps=ideal(sub(A,B))
    assert ideal(multiply(A,B))<=op(A)*ideal(B)
    assert ideal(multiply(A,B))<=ideal(A)*op(B)
    assert ideal(sub(power(A,m),power(B,m)))<=eps*m*theta**(m-1)<=eps/(1-theta)
    noncomm+=int(multiply(A,B)!=multiply(B,A))
    ncheck+=1
for k in range(1,1000):
    theta=F(k%1000,1000)
    m=1+k%80
    assert m*theta**(m-1)<=sum(theta**j for j in range(m))<=1/(1-theta)
# equality in the first-order power bound for A=theta, B nearly equal
assert ideal(sub(power([[F(1,2)]],1),power([[F(1,3)]],1)))==F(1,6)
print(f'{ncheck} exact matrix/cut cases ({noncomm} noncommuting), 999 geometric peak guards PASS')
