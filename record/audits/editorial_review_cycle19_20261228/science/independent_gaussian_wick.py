"""Exact finite Wick/marginal and Dirichlet interface controls for TRACE1817."""
import itertools
from fractions import Fraction as F
import json
import sys


def require(cond, msg):
    if not cond:
        raise ArithmeticError(msg)


# Complex arithmetic over rational pairs, no floating point.
def z(a,b=0): return (F(a),F(b))
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def neg(a): return (-a[0],-a[1])
def sub(a,b): return add(a,neg(b))
def mul(a,b): return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def conj(a): return (a[0],-a[1])
def scale(a,b): return (a[0]*b,a[1]*b)
def sq(a): return a[0]*a[0]+a[1]*a[1]
def zsum(xs):
    a=z(0)
    for x in xs: a=add(a,x)
    return a
def mm(A,B):
    return [[zsum(mul(a,b) for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def star(A): return [[conj(c) for c in col] for col in zip(*A)]
def tr(A): return zsum(A[i][i] for i in range(len(A)))
def submat(A,B): return [[sub(a,b) for a,b in zip(x,y)] for x,y in zip(A,B)]
def hs(A): return sum(sq(x) for r in A for x in r)
def outer(v): return [[mul(a,conj(b)) for b in v] for a in v]
def expectation(vals): return sum(vals,F(0))/len(vals)
def pt(A, dims, keep):
    a,c=dims
    if keep=="A":
        return [[zsum(A[i*c+k][j*c+k] for k in range(c)) for j in range(a)] for i in range(a)]
    return [[zsum(A[i*c+k][i*c+r] for i in range(a)) for r in range(c)] for k in range(c)]


# A finite exact law with the same balanced second and fourth moments as
# standard proper complex Gaussian: mass 1/2 at zero, 1/8 at each ±1±i.
# The balanced Wick identity uses no unbalanced fourth moment.
atoms=[z(0)]*4+[z(a,b) for a,b in itertools.product([-1,1],repeat=2)]
require(expectation([sq(x) for x in atoms])==1,"variance")
require(expectation([sq(x)**2 for x in atoms])==2,"fourth moment")
require(zsum(mul(x,x) for x in atoms)==z(0),"proper")
cases=0;samples=0
for da,dc in [(2,2),(2,3),(3,2),(3,3)]:
    dim=da*dc
    for fixture in range(3):
        L=[[z(((i+1)*(j+2)+fixture)%5-2,((i+2)*(j+1)+2*fixture)%7-3)
            for j in range(3)] for i in range(dim)]
        cov=mm(L,star(L))
        meanA,meanC=pt(cov,(da,dc),"A"),pt(cov,(da,dc),"C")
        O=[[z((i+2*j+fixture)%5-2,(2*i+j+fixture)%3-1) for j in range(dim)] for i in range(dim)]
        quad_mean=tr(mm(O,cov));quad_expected=tr(mm(mm(mm(O,cov),star(O)),cov))
        require(quad_expected[1]==0,"positive variance")
        valsA=[];valsC=[];valsQ=[]
        for xs in itertools.product(atoms,repeat=3):
            y=[zsum(mul(u,v) for u,v in zip(row,xs)) for row in L]
            yy=outer(y)
            valsA.append(hs(submat(pt(yy,(da,dc),"A"),meanA)))
            valsC.append(hs(submat(pt(yy,(da,dc),"C"),meanC)))
            valsQ.append(sq(sub(tr(mm(O,yy)),quad_mean)))
            samples+=1
        eA,eC,eQ=map(expectation,[valsA,valsC,valsQ])
        require(eA==tr(mm(meanC,meanC))[0],"Wick opposite marginal A")
        wrong = "--bad-wick" in sys.argv
        require(eC==tr(mm(meanA,meanA))[0]+(1 if wrong else 0),"Wick opposite marginal C")
        require(eQ==quad_expected[0],"complex quadratic Wick variance")
        cases+=1

# Exact sine Dirichlet identity can be checked polynomially after factoring
# sin(theta): a_j' = U_j(cos(theta)), with a_{-1}'=a_H'=0 at roots U_H.
# Polynomial Euclidean remainder verifies the eigenvector relation and energy
# identity at every zero of U_H, for each H in the checked range.
def trim(p):
    while len(p)>1 and p[-1]==0:p.pop()
    return p
def addp(a,b):
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def scalep(a,c):return trim([x*c for x in a])
def subp(a,b):return addp(a,scalep(b,-1))
def prodp(a,b):
    r=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]+=x*y
    return trim(r)
def rem(a,b):
    a=a[:]
    while len(a)>=len(b) and a!=[0]:
        shift=len(a)-len(b)
        a=subp(a,[F(0)]*shift+scalep(b,a[-1]/b[-1]))
    return a
def sump(ps):
    a=[F(0)]
    for p in ps:a=addp(a,p)
    return a

U=[[F(1)],[F(0),F(2)]]
for j in range(2,65):U.append(subp(prodp([0,2],U[-1]),U[-2]))
for H in range(2,65):
    a=[[F(0)]]+U[:H]+[[F(0)]]
    e=sump(prodp(subp(a[i+1],a[i]),subp(a[i+1],a[i])) for i in range(H+1))
    norm=sump(prodp(u,u) for u in U[:H])
    require(rem(subp(e,prodp([2,-2],norm)),U[H])==[0],"Dirichlet energy identity on the roots")
print(json.dumps({"result":"PASS","finite_correlated_covariance_fixtures":cases,
                  "exact_joint_moment_samples":samples,
                  "dirichlet_polynomial_identities":63,
                  "scope":"proper complex balanced Wick moments, opposite marginal variance, and Dirichlet identity; not Gaussian concentration or a quantum asymptotic"},indent=2))
