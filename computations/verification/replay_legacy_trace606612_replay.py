if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import permutations,product
from collections import Counter
from math import gcd,factorial,comb
import random
import sympy as sp
L=sp.Matrix([[3,-4],[-2,3]]); I=sp.eye(2)
# count all permutations connected; independent exponent gcd and primitive block annihilation
r=random.Random(606612); count=0; bc=0
for n in range(2,8):
 for sig in permutations(range(n)):
  if sig==tuple(range(n)):continue
  pi=[sig[(i+1)%n] for i in range(n)]; order=[];j=sig[0]
  while j not in order:order.append(j);j=pi[j]
  if len(order)!=n or order[-1]!=n-1:continue
  count+=1
  lengths=[r.randrange(1,5) for i in range(n)];tt=[sum(lengths[:i]) for i in range(n)];ss=[0]*n;time=0
  for i in order:ss[i]=time;time+=lengths[i]
  d=[s-t for s,t in zip(ss,tt)];G=gcd(*d);assert G==gcd(*(tt[sig[i]]-tt[i] for i in range(n)))==gcd(*(ss[sig[i]]-ss[i] for i in range(n)))>0
  assert all(ss[sig[i]]-ss[i]==d[(i-1)%n]-d[i] for i in range(n))
  assert all(tt[sig[i]]-tt[i]==d[(i-1)%n]-d[sig[i]] for i in range(n))
  if n<=6 or count%19==0:
   cyc=[];rem=set(range(n))
   while rem:
    a=min(rem);c=[];j=a
    while j not in c:c.append(j);rem.remove(j);j=sig[j]
    cyc.append(c)
   T=tt[-1];D=L**G-I;B=[];C=[]
   for cell in cyc:
    a=cell[0]
    for i in cell[1:]:
     b=(L**(T-ss[i])-L**(T-ss[sig[i]]))*D.inv();c=(L**tt[i]-L**tt[a])*D.inv();assert all(v.q==1 for v in b+c);B.append(b);C.append(c)
   assert len(C)%2==0 and sum((b*c for b,c in zip(B,C)),sp.zeros(2))==sp.zeros(2);bc+=1
# signed cap and packing arithmetic
for S in range(2,18,2):
 for m in [100,101,200]:
  ell=2
  if 2*S*ell>m:continue
  P=Q(1)
  for j in range(1,2*S):P*=1-Q(2*S*ell-j,m)
  raw=Q(factorial(2*S),2**S*factorial(S+1))*m*m*comb(m-2*S*ell+2*S-1,2*S-1)/(2*S)
  assert raw==Q(m**(2*S+1),2**S*factorial(S+1))*P
  assert sum((-1)**k*comb(S,k) for k in range(S+1))==0
# exponent guards (606,608,612)
sigma=Q(99,100);assert -sigma/2+Q(49,50)*(1-sigma/2)==Q(-1,10000)
assert 1-2*sigma==Q(-49,50) and 1-4*sigma==Q(-74,25)
gamma=Q(4,5);a=Q(1,8);delta=(a-1)*(1+gamma)/2
assert delta==Q(-63,80) and 2*a+delta==Q(-43,80)
assert 1+a+delta==Q(27,80) and 1+a+delta-Q(1,2)==Q(-13,80)
assert 1+a+(a-1)*(2+gamma)/2==Q(-1,10)
assert 1+2*Q(-1,10)==Q(4,5)
# independent cyclotomic polynomial divisibility: all odd orders through 299 and various composite cases
x=sp.symbols('x');f=100*(x**129-x**125)+900*(x**225-x**29)+3*(x**198-x**56)+6*(x**224-x**30)+3*(x**254-1)
for d in list(range(3,301,2))+[343,441,625,729,1029]:
 # reduce exponents first, then cyclotomic division
 p=sp.Poly(sum(co*x**(i[0]%d) for i,co in sp.Poly(f,x).terms()),x)
 assert not p.rem(sp.Poly(sp.cyclotomic_poly(d,x),x)).is_zero
# two homometric spectra exact ordered pair and cubic polynomial
A=(0,1,2,4,5);B=(0,1,2,3,6)
D=lambda a:Counter((x-y)%10 for x,y in product(a,repeat=2)); assert D(A)==D(B)
C=lambda a:Counter((x+y-2*z)%10 for x,y,z in product(a,repeat=3)); assert [C(A)[j] for j in range(10)]==[11,12,15,12,14,14,14,12,11,10];assert [C(B)[j] for j in range(10)]==[15,14,15,12,12,10,12,12,11,12]
assert Q(6,4)*Q(-2,125)==Q(-3,125) and Q(-3,125)*Q(3,4)/6==Q(-3,1000)
# exact finite Walsh projection identity in group ring for 8 signed clocks using four arbitrary phase collections
rt=random.Random(100); tests=0
for k in range(1,5):
 for q in range(4):
  n=[rt.randrange(-5,6) for i in range(k-1)];n.append(-sum(n));A=[tuple(rt.randrange(11) for _ in range(5)) for c in range(4)]
  # convolution for singleton products, Laurent group ring on Z11
  rhs=Counter(); lhs=Counter()
  for f in range(4):
   for a in product(A[f],repeat=k):lhs[sum(i*j for i,j in zip(a,n))%11]+=4*(f==0)-1
  # precompute Walsh transforms of individual traces in the exact group ring
  W=[]
  for ni in n:
   V=[]
   for c in range(4):
    v=Counter()
    for f in range(4):
     for a in A[f]:v[ni*a%11]+=(-1)**(c&f).bit_count()
    V.append(v)
   W.append(V)
  for cs in product(range(4),repeat=k):
   xor=0
   for c in cs:xor^=c
   if not xor:continue
   p=Counter({0:1})
   for i,c in enumerate(cs):
    z=Counter()
    for a,v in p.items():
     for b,w in W[i][c].items():z[(a+b)%11]+=v*w
    p=z
   for j,v in p.items():rhs[j]+=v
  assert all(rhs[j]==lhs[j]*4**(k-1) for j in range(11));tests+=1
print('PASS connected permutations',count,'block BC identities',bc,'cyclotomic orders 154, canonical packing, exact exponent margins, homometric cubic and Walsh tests',tests)
