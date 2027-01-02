"""Finite author gate independent from peer's actual physical/coset program."""
from fractions import Fraction as F
import math,itertools,collections,json
from sympy import Matrix,diag,eye
seen=collections.Counter()
def ck(k,x):
    if not bool(x):raise ArithmeticError(k)
    seen[k]+=1
def pell(t):
    a,b=1,0
    for _ in range(t):a,b=3*a+4*b,2*a+3*b
    return a,b
# Check primitive surjectivity (no requirement that each or even any coordinate be a unit).
for n in (3,6,9,10,12,15,21,30,35):
    for q in itertools.product(range(-5,6),repeat=2):
        if math.gcd(*q)!=1:continue
        buckets=collections.Counter((q[0]*i+q[1]*j)%n for i,j in itertools.product(range(n),repeat=2))
        ck("all primitive modular image fibers",dict(buckets)=={x:n for x in range(n)})
        for j in range(5):
            lo=F(j,5)-F(1,16);hi=lo+F(1,8)
            grid={r for r in range(n) if any(lo<=F(r,n)+k<=hi for k in (-1,0,1))}
            ck("wrapped closed arc excluded mass",sum(buckets[r] for r in range(n) if r not in grid)>= n*n*(F(7,8)-F(1,n)))
    bad=collections.Counter((3*i+6*j)%n for i,j in itertools.product(range(n),repeat=2))
    if n%3==0:ck("adverse nonprimitive can fail even character marginal",len(bad)<n)
ck("adverse no coordinatewise unit needed",math.gcd(5,35)==5 and math.gcd(7,35)==7 and math.gcd(5,7)==1)
# Actual diagonal and transposed Pell blocks in the 4D physical example. Generate points by their true grids, then get w=Cx as exact integers.
P=Matrix([[3,4],[2,3]])
for t in range(1,15):
    a,b=pell(t);c,d=pell(3*t);n=2*b+1
    S=P**(2*t)-eye(2);T=P**(6*t)-eye(2)
    ell=2*b; fr=abs(int(S.det()*T.det()))/n**4
    ck("Pell exact covolume and growing overabundance",abs(S.det()*T.det())==64*b*b*d*d and 64*b*b*d*d>n**4*2**t)
    ck("fast cubic identity",d==3*a*a*b+2*b**3)
    ck("primitive slow lattice vector within N",S.T*(P.T**(-t))*Matrix([0,1])==Matrix([ell,0]) and ell<n)
    ck("fast block lattice generator",T.T*(P.T**(-3*t))*Matrix([0,1])==Matrix([2*d,0]))
    q=(P.T**(-t))*Matrix([0,1]);q=(int(q[0]),int(q[1]))
    ck("actual primitive slow endpoint",math.gcd(*q)==1)
    for i,j in itertools.product(range(min(19,2*b)),range(min(19,4*b))):
        x=(F(i,2*b),F(j,4*b))
        w=tuple(int(S[k,0])*x[0]+int(S[k,1])*x[1] for k in range(2))
        ck("literal finite closed lift",w[0].denominator==1 and w[1].denominator==1)
        if max(x)<F(1,16):
            p=(sum(z*(int(y)%n) for z,y in zip(q,w)))%n
            ck("joint primitive phase on actual small cell",F(p,n)==F(ell,n)*x[0] and p<=n//8)
# Rational similarity presentation in ambient 3D: invariant minimal quadratic block no coordinate eigenspace required.
T=Matrix([[1,2,1],[0,1,1],[0,0,1]])
for i in range(1,12):
    a,b=pell(i); S=P**(2*i)-eye(2);F3=T*diag(P,1)*T.inv()
    v0=T*Matrix([0,1,0]);v1=F3*v0
    ck("minimal actual invariant rational subspace", (F3**2-6*F3+eye(3))*v0==Matrix([0,0,0]) and Matrix.hstack(v0,v1).rank()==2)
    q=T*Matrix([*list((P**(-i))*Matrix([1,0])),0]);w=(F3**(2*i)-eye(3))*q
    ck("short image from actual invariant radical-free block",w==T*Matrix([0,2*b,0]) and w!=Matrix([0,0,0]))
print(json.dumps({"strict_cases":sum(seen.values()),"groups":dict(seen),"negative_classes":3,"scope":"finite author controls on 17fb05ef and 952dfda6; no numerical evidence for necessity of failure of echo decay"},sort_keys=True,indent=2))
