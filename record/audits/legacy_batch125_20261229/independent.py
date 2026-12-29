"""Independent exact constituent controls, not native asymptotic simulation."""
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd, isqrt
from collections import Counter
import argparse,json
p=argparse.ArgumentParser();p.add_argument('--negative',choices=['dyadic','complex-square','separation','alias','quotient','carrier']);args=p.parse_args()
counts=Counter()
def require(ok,label):
    if not ok: raise ArithmeticError(label)
    counts[label]+=1
# Collective weighted phase detection in finite exact circle coordinates:
# chord is not computed, but torus distance lower bound follows inverse integer basis.
w=(-4,3);v=(7,-5);u=(3,-2)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
det=lambda a,b:a[0]*b[1]-a[1]*b[0]
dist=lambda a,n:min(a%n,-a%n)
for n in range(2,50):
 for d in product(range(n),repeat=2):
    delta=max(dist(x,n) for x in d)
    ds=sorted(dist(dot(l,d),n) for l in (w,v,u))
    require(11*ds[-1]>=delta,'collective_detection')
    require(22*ds[-2]>=delta,'collective_two_directions')
for a,b in combinations((w,v,u),2):require(abs(det(a,b))==1,'collective_unimodular_pairs')
# Squared shell-weight convolution bound with exact weights (ratios <=1/2 -> even stronger 1/4 here):
for n in range(2,11):
 for bits in product((-1,0,1),repeat=n-1):
    means=[F(0)]
    for inc in bits:means.append(means[-1]+inc)
    L=sum(F(1,4**j)*x*x for j,x in enumerate(means))
    R=sum(F(1,4**(j+1))*x*x for j,x in enumerate(bits))
    require(L<=4*R,'dyadic_hardy')
# Complex Gaussian rational square vs absolute square, and repeated word cycle.
class C:
 def __init__(self,a=0,b=0):self.a=F(a);self.b=F(b)
 def __add__(self,z):return C(self.a+z.a,self.b+z.b)
 def __mul__(self,z):return C(self.a*z.a-self.b*z.b,self.a*z.b+self.b*z.a)
 def __eq__(self,z):return self.a==z.a and self.b==z.b
 def sq(self):return self*self
 def abs2(self):return self.a*self.a+self.b*self.b
def csum(xs):
 s=C()
 for x in xs:s=s+x
 return s
def mm(A,B):
 return [[csum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B))] for i in range(len(A))]
for code in product(range(4),repeat=4):
 A=[[C((code[2*i+j]&1)-1,(code[2*i+j]>>1)) for j in range(2)]for i in range(2)]
 B=[[z.sq() for z in row] for row in A]
 for d in range(1,6):
    direct=[]
    for path in product(range(2),repeat=d):
      t=C(1)
      for j in range(d):t=t*A[path[(j+1)%d]][path[j]]
      direct.append(t.sq())
    M=B
    for _ in range(d-1):M=mm(B,M)
    require(csum(direct)==csum(M[i][i] for i in range(2)),'complex_repeated_trace')
# Independent separated stripe checks, varying initial and later weights.
for r in range(3,7):
 for signs in product((-1,1),repeat=r):
    l=[s*257**i for i,s in enumerate(signs)]
    require(sum(map(abs,l))<=2*10**12,'weight_cap')
    for i,j in combinations(range(r),2):
      require(l[i]*(-233 if l[i]>0 else 233)!=0 and abs(l[i])<abs(l[j]),'weight_nonzero')
      require(not ({l[i]*k for k in range(-233,234) if k}&{l[j]*k for k in range(-233,234) if k}),'separated_stripes')
    for i in range(r):
      for hop,tar,expected in [(lambda a,b:3*a-4*b,7,[(i,1,-1)]),(lambda a,b:3*a-4*b,-4,[(i,0,1)]),(lambda a,b:17*a-24*b,-4,[])]:
       actual=[(j,a,b)for j in range(r)for a,b in product(range(-1,2),range(-9,10))if l[j]*hop(a,b)==l[i]*tar]
       require(actual==expected,'isolated_first_jet')
    for ww in (-4,-24):
     later=[(-1)**i*(i+2) for i in range(r)]
     anchor=ww*dot(l,later)
     for i in range(r):
      for shift in (-233,-4,7,233):
       x=[ww*t for t in later];x[i]+=shift
       require(dot(l,x)==anchor+l[i]*shift,'varying_anchor')
# Carrier counting via direct finite enumeration, conditional pair law including equal positions and every sign pair.
for n in range(2,8):
 for k in range(2,5):
    # two sums distributions, compared against direct carrier for small cases
    one=Counter(map(sum,product(range(n),repeat=k)))
    total=sum(v*v for v in one.values())
    require(total>=F(n**(2*k),2*n*k),'carrier_nonempty')
    for fixed_p,fixed_q in ((2,0),(1,1),(0,2)):
      rem=Counter(sum(a[:k-fixed_p])-sum(a[k-fixed_p:]) for a in product(range(n),repeat=2*k-2))
      mass=sum(rem.values())
      require(mass==n**(2*k-2),'conditional_marginal_count')
      accum=0
      for a,b in product(range(n),repeat=2):
       target=-(a+b if fixed_p==2 else a-b if fixed_p==1 else -a-b)
       c=rem[target];accum+=c
       require(c*n*n<=4*total,'conditional_pair_density')
      require(accum==total,'conditional_pair_normalization')
# Quotient all-original outside subgroup; check finite cyclic analogues of good preimage exactly
for n in range(2,16):
 for a,b,c in product(range(n),repeat=3):
    B={c*x%n for x in range(n)}
    Bplus={(y+b*x)%n for y in B for x in range(n)}
    pre={x for x in range(n)if a*x%n in Bplus}
    quo=lambda x:min((x-y)%n for y in B)
    qimage={quo(b*x)for x in range(n)}
    require(pre=={x for x in range(n)if quo(a*x)in qimage},'quotient_preimage')
# Product charge algebra exact using independent enumeration.
for l in range(1,9):
 for A in product((F(0),F(1),F(1,2)),repeat=l):
    rho=F(1,100);b=F(2,3)
    lhs=F(1);prodall=F(1)
    for a in A:lhs*=a;prodall*=a+b*rho
    require(prodall-lhs<=(1+b*rho)**l-1,'charge_product_bound')
# Deliberately false versions, same fail paths in -O.
if args.negative=='dyadic':
 require(sum(F(1,4**j)*j*j for j in range(20))<=F(1,4),'bad_dyadic_constant')
if args.negative=='complex-square':
 require(C(0,1).sq()==C(C(0,1).abs2()),'bad_absolute_square')
if args.negative=='separation':
 require(not ({1*k for k in range(1,234)}&{2*k for k in range(1,234)}),'bad_unseparated')
if args.negative=='alias':
 require(len({(257*k)%257 for k in range(-233,234)})==467,'bad_modular_alias')
if args.negative=='quotient':
 require({x for x in range(6)if x%6 in {0,3}}=={x for x in range(6)if x%6==0},'bad_drop_bad_images')
if args.negative=='carrier':
 require(all(gcd(m,m)<m for m in range(2,10)),'bad_equal_clock_good')
print(json.dumps({'checks':sum(counts.values()),'categories':counts},sort_keys=True))
