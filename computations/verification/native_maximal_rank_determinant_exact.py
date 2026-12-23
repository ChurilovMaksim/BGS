"""Finite exact hook/class and Borel determinant identities, not native trace estimates."""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial, comb

def require(x):
    if not x: raise AssertionError("hook/determinant identity")
def cyc_from_order(a):
    p=[0]*len(a)
    for i,j in zip(a,a[1:]+a[:1]): p[i]=j
    return p
def inv(p):
    q=[0]*len(p)
    for j,k in enumerate(p):q[k]=j
    return q
def clens(p):
    seen=set(); l=[]
    for i in range(len(p)):
        if i not in seen:
            s=0
            while i not in seen:seen.add(i);s+=1;i=p[i]
            l.append(s)
    return l
def sym(h,K):
    e=[0]*(K+1); e[0]=1
    c=e.copy()
    for x in h:
        for i in range(K,0,-1):e[i]+=x*e[i-1]
        for i in range(1,K+1):c[i]+=x*c[i-1]
    return e,c
def polymul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
def polypow(a,k):
    b=[Q(1)]
    for _ in range(k):b=polymul(a,b)
    return b
n=0
for h in [(2,-1,3),(1,4,0,-2),(0,0,0),(3,),(-2,-3)]:
    N=len(h);K=7;e,c=sym(h,K)
    for k in range(1,K+1):
       a=cyc_from_order(tuple(range(k))); v=0
       for perm in permutations(range(1,k)):
          b=cyc_from_order((0,)+perm); b=inv(b)
          t=1
          for l in clens([b[a[i]] for i in range(k)]): t*=sum(x**l for x in h)
          v+=t
       def hook(j):
          return sum((-1)**i*c[k-j+i]*e[j-i] for i in range(j+1))
       target=factorial(k-1)*sum(Q(hook(j),comb(k-1,j)) for j in range(k))
       require(v==target)
       Z=Q((-1)**k*v,k*N**k*factorial(k-1))
       # coefficient of z^k of det(I-tzH/N)/det(I+(1-t)zH/N)
       # integer t polynomial exactly integrated from 0 to 1.
       P=[Q(0)]*(k+1)
       for j in range(k+1):
          # numerator coefficient (-1)^j t^j e_j/N^j
          # inverse denominator coefficient (-1)^(k-j)(1-t)^(k-j) h_(k-j)/N^(k-j)
          p=polymul([Q(0)]*j+[Q((-1)**k*e[j]*c[k-j],N**k)],polypow([Q(1),Q(-1)],k-j))
          for i,x in enumerate(p):P[i]+=x
       require(sum(x/Q(i+1) for i,x in enumerate(P))==Z)
       n+=1
print("PASS: exact hook class/Borel determinant",n,"degree/eigenvalue cases")
# Mark the cycle count using H tensor I_v, keeping the original denominator N.
n=0
for h in [(2,-1),(1,3,5)]:
 N=len(h)
 for v in range(4):
  e,c=sym(h*v,7)
  for k in range(1,8):
   a=cyc_from_order(tuple(range(k))); acc=0
   for perm in permutations(range(1,k)):
     b=inv(cyc_from_order((0,)+perm))
     lengths=clens([b[a[i]] for i in range(k)])
     t=v**len(lengths)
     for l in lengths:t*=sum(x**l for x in h)
     acc+=t
   # Direct integration of each numerator/denom coefficient term.
   val=sum(Q((-1)**k*e[j]*c[k-j]*factorial(j)*factorial(k-j),N**k*factorial(k+1)) for j in range(k+1))
   require(val==Q((-1)**k*acc,k*N**k*factorial(k-1)))
   n+=1
print("PASS: integer cycle marker keeps N normalization",n,"degree/marker cases")
"""Finite exact algebra replay for ordered suffix averages and binary Schur compression.
Uses two rational weighted 2x2 unitary grades; does not simulate the native map.
"""
import sympy as sp
from itertools import product

def require(cond):
    if not cond: raise AssertionError('exact binary identity')
I=sp.eye(2); Z=sp.zeros(2); W=[sp.Rational(3,5)*sp.Matrix([[0,1],[1,0]]),sp.Rational(4,5)*sp.diag(1,-1)]
p=[sp.Rational(9,25),sp.Rational(16,25)]
U=sum(W,Z);B=sum((p[i]*W[i] for i in range(2)),Z);gamma=sum(t*t for t in p)
require(U*U.H==I)
n=0
for a,b in product(range(5),repeat=2):
    out=sp.zeros(2)
    for word in product(range(2),repeat=max(a,b)):
        prob=sp.prod(p[j] for j in word)
        A=I;C=I
        for j in word[:a]:A=A*W[j]
        for j in word[:b]:C=C*W[j]
        out+=prob*A.H*C
    exp=gamma**min(a,b)*(B**(b-a) if b>=a else B.H**(a-b))
    require(out==exp);n+=1
print('PASS: exact suffix moments',n)
n=0
for x,y in [(sp.Rational(4,5),sp.Rational(9,10)),(sp.Rational(9,10),sp.Rational(9,10)),(sp.Rational(5,6),sp.Rational(5,6))]:
    F0=x*U*(I-x*U).inv(); G0=y*U.H*(I-y*U.H).inv()
    F1=x*(U-y*I)*(I-x*U).inv(); G1=y*(U.H-x*I)*(I-y*U.H).inv()
    Rx=B.H/x*(I-B.H/x).inv(); Ry=B/y*(I-B/y).inv()
    Rxy=gamma/(x*y-gamma)*(I+Rx+Ry)
    F=F0+Ry*F1; G=G0+G1*Rx; C=G1*(Rxy-Rx*Ry)*F1
    blocks=[[G,G*F+C],[I,F]]
    T=sp.BlockMatrix(blocks).as_explicit()
    for l in range(1,6):
        accum=0
        for colors in product(range(2),repeat=l):
            v=I
            for j in range(l):v=blocks[colors[(j+1)%l]][colors[j]]*v
            accum+=sp.trace(v)
        require(sp.simplify(sp.trace(T**l)-accum)==0);n+=1
    for a in [sp.Rational(1,10),sp.Rational(-1,13),sp.Rational(0),sp.Rational(2,7)]:
        require(sp.simplify((sp.eye(4)+a*T).det()-(I+a*(F+G)-a*a*C).det())==0);n+=1
    if x==y:
        require(C==C.H)
        require(C[0,0]>=0 and C[1,1]>=0 and C.det()>=0);n+=1
print('PASS: binary cycle, Schur and conjugate covariance',n)
