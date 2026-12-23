"""Exact scalar Laurent coefficient checks, not numerical evidence about native U."""
from fractions import Fraction as F
from itertools import product
from math import comb,factorial
from collections import defaultdict

def require(condition):
    if not condition: raise AssertionError('uncharged spectral cycle identity')
def C(n,k):return comb(n,k) if 0<=k<=n else 0
def G(l,r,d):
    if l==1 and r==0:return 0
    return sum(C(l+r-1,l-1-h)*C(l+h-1,h)*(int(d==0) if h==0 else C(d-1,h-1)) for h in range(l))
def mul(A,B,M):
    out=defaultdict(int)
    for (a,b),i in A.items():
        for (c,d),j in B.items():
            if a+c<=M and b+d<=M:out[a+c,b+d]+=i*j
    return dict(out)
def add(A,B):
    out=defaultdict(int,A)
    for k,v in B.items():out[k]+=v
    return dict(out)
M=7; P={(max(r,0),max(-r,0)):1 for r in range(-M,M+1)}
Ppow={1:P}
for l in range(2,8):Ppow[l]=mul(Ppow[l-1],P,M)
ng=0
for l in range(1,8):
    for r in range(M+1):
        for d in range(M-r+1):
            expect=Ppow[l].get((d+r,d),0)-(int(r==0 and d==0) if l==1 else 0)
            require(G(l,r,d)==expect);require(expect>=0);ng+=1
print('PASS: independent scalar power and positive Vandermonde coefficient',ng)
for l in range(2,8):
    for m in range(M+1):
        diff=sum((-1)**j*C(l,j)*C(m-j+l-1,l-1)**2 for j in range(l+1))
        require(Ppow[l].get((m,m),0)==diff and diff>0)
print('PASS: exact one-label one-cycle finite-difference sign',6*(M+1))
def ibeta(l,j):
    k=l+j
    return (F(1+(-1)**k,k+1)-F(((-1)**l+(-1)**j)*factorial(l)*factorial(j),factorial(k+1)))/(l*j)
# Use real phases ±1 with repeated labels to test the quadratic spectral filter.
np=0
for phases in [(1,-1),(1,1,-1),(1,-1,-1,1),(1,1,1)]:
 n=len(phases)
 tr={l:{(a,b):F(c*sum(v**abs(a-b) for v in phases),n) for (a,b),c in Ppow[l].items()} for l in Ppow}
 tr[1][0,0]=0
 q=lambda r:F(sum(v**abs(r) for v in phases),n)
 for k in range(2,8):
  for m in range(M+1):
   direct=sum(ibeta(l,k-l)*mul(tr[l],tr[k-l],M).get((m,m),0) for l in range(1,k))
   filt=sum(ibeta(l,k-l)*sum(q(r)**2*sum(G(l,abs(r),d)*G(k-l,abs(r),m-abs(r)-d) for d in range(m-abs(r)+1)) for r in range(-m,m+1)) for l in range(1,k))
   require(direct==filt)
   if k%2==0:require(filt>=0)
   else:require(filt==0)
   np+=1
print('PASS: exact two-cycle quadratic spectral contraction and sign',np)
# Rational polynomial moments in the canonical squared tent.
def moment(power):
    # w=16(4s−5)^2 on [5/4,3/2], 16(7−4s)^2 on [3/2,7/4].
    def side(lo,hi,a,b):return 16*sum(F(c,power+i+1)*(hi**(power+i+1)-lo**(power+i+1)) for i,c in enumerate((a*a,2*a*b,b*b)))
    return side(F(5,4),F(3,2),-5,4)+side(F(3,2),F(7,4),7,-4)
def coeff(l):return F(factorial(2*l-2),factorial(l-2)*factorial(l-1)**2)
one=0;two=0
for k in range(2,15):
 h=1-F(7*k,100)
 if k%2:
  one-=F(2*factorial(k-1),k*(k+1))*coeff(k)*h**(k-2)*moment(k)
 else:
  two+=F(factorial(k-1),2)*sum(ibeta(l,k-l)*coeff(l)*coeff(k-l)*F(factorial(l-2)*factorial(k-l-2),factorial(k-3)) for l in range(2,k-1))*h**max(0,k-3)*moment(max(2,k-1))
# k=2 sum is empty; moment(k−1) combines f=s²w with h^{k−3}.
require(F(-710)<one<F(-709));require(F(1092913,1000)<two<F(1092914,1000))
require(one+two>F(3831622,10000))
print('PASS: exact canonical moments and signed one-plus-two-cycle lower bound',float(one),float(two),float(one+two))
