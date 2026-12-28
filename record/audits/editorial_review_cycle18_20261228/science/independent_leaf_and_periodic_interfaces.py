"""Finite exact interfaces for TRACE1816/1817 geometry, not an analytic limit."""
import hashlib
import itertools
import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import re
import sys


def require(cond, msg):
    if not cond:
        raise ArithmeticError(msg)


root = Path(sys.argv[1])
p = root / "mathematics/fixed-map/native-nonpair-leaf-line-porosity-obstruction.md"
raw = p.read_bytes()
body, n = re.subn(rb"\*\*Registry:\*\*[^\n]*\n\n", b"", raw, count=1)
require(n == 1 and hashlib.sha256(body).hexdigest() ==
        "29acd0a1a6e5d67bb9b823227bec4a25dd87220f6e1564c25cdfb75617f9f102",
        "original reviewed source bytes")

# On the moving outgoing plane, the orthogonal quotient by D_id or D_swap
# has squared norm exactly half the original norm. Common shift >= half.
def dot(v,w):
    return sum(a*b for a,b in zip(v,w))
def minus(v,w):
    return tuple(a-b for a,b in zip(v,w))
def proj_complement(v, orthogonal_basis):
    out=v
    for b in orthogonal_basis:
        out=minus(out,tuple(F(dot(v,b),dot(b,b))*x for x in b))
    return out


basis=[[(1,0,1,0),(0,1,0,1)],[(1,0,0,1),(0,1,1,0)],[(1,1,1,1)]]
if "--bad-projection" in sys.argv:
    basis[0]=[(1,0,0,0),(0,1,0,1)]
pc=0
for a,b in itertools.product(range(-25,26),repeat=2):
    v=(F(a),F(b),F(0),F(0))
    n2=dot(v,v)
    for k,B in enumerate(basis):
        q=proj_complement(v,B)
        n3=dot(q,q)
        require(n3 >= n2/2,"positive quotient lower singular value")
        if k<2:
            require(n3 == n2/2,"paired quotient exact norm identity")
        pc+=1
# Exact differentiability-support interface at normalized monotone tangent.
tc=0
for den in range(1,151):
    for j in range(den+1):
        a,b=F(j,den),F(den-j,den)
        require(a*a+b*b>=F(1,2),"nonzero tangent")
        for B in basis:
            q=proj_complement((a,b,F(0),F(0)),B)
            require(dot(q,q)>=F(1,4),"quotient tangent remains nonzero")
            tc+=1


def mm(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*B)) for r in A)
def det(A):
    return A[0][0]*A[1][1]-A[0][1]*A[1][0]
I=((1,0),(0,1))
def power(A,m):
    if m<0:
        A=((A[1][1],-A[0][1]),(-A[1][0],A[0][0]));m=-m
    out=I
    while m:
        if m&1:out=mm(out,A)
        A=mm(A,A);m//=2
    return out
# Both transpose conventions share the determinant trace relation; both
# signed directions are checked. Finite kernels use SNF d1=gcd(entries),
# d2=|det|/d1 for a nonsingular integer 2x2 matrix.
seq=[2,6]
for m in range(2,13):seq.append(6*seq[-1]-seq[-2])
kc=0;dc=0
for L in (((3,2),(4,3)),((3,4),(2,3))):
    require(det(L)==1,"unimodular")
    for m in range(-12,13):
        if not m:continue
        P=power(L,m)
        A=tuple(tuple(P[i][j]-I[i][j] for j in range(2)) for i in range(2))
        D=abs(det(A))
        require(D==seq[abs(m)]-2 and D>0,"signed determinant trace recurrence")
        d1=gcd(*[a for r in A for a in r]);d2=D//d1
        require(d1*d2==D and d2%d1==0,"Smith invariants")
        dc+=1
        for q in range(2,51):
            expected=gcd(d1,q)*gcd(d2,q)
            direct=sum((A[0][0]*x+A[0][1]*y)%q==0 and
                       (A[1][0]*x+A[1][1]*y)%q==0
                       for x,y in itertools.product(range(q),repeat=2))
            require(direct==expected,"finite kernel cardinality")
            kc+=1
# Exact exponents in the logarithmic cutoff argument.
delta=F(1,100)
require(-F(1,2)+F(1,10)+8*delta==-F(8,25),"anti-Wick exponent")
require(-F(1,2)+F(1,10)+delta==-F(39,100),"Lipschitz packet exponent")
require(-1+F(1,10)<-delta,"rounding margin")
for alpha in [F(1,1),F(1,2),F(1,10),F(1,100),F(1,1000)]:
    require(delta*alpha**2/2-2*delta*alpha**2<0,"short-return exponent")
print(json.dumps({"result":"PASS","source_sha256":hashlib.sha256(raw).hexdigest(),
                  "preheader_sha256":hashlib.sha256(body).hexdigest(),
                  "quotient_exact_vector_checks":pc,"normalized_tangent_checks":tc,
                  "signed_determinants":dc,"finite_kernel_counts":kc,
                  "log_cutoff_exponents":["-8/25","-39/100","-9/10"],
                  "scope":"finite linear interfaces and exact cutoff margins; no full analytic/quantum result"},indent=2))
