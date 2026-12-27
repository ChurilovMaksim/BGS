if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from math import comb,factorial
from itertools import product
from collections import defaultdict
import sympy as s
x=s.symbols('x')
m2=1/(2*(1-x*x));m4=3*m2*m2-s.Rational(3,8)/(1-x**4)
m6=15*m2**3-s.Rational(45,8)*m2/(1-x**4)+s.Rational(5,4)/(1-x**6)
res=s.factor(3*m2*m4*(1+x)/(1-x)+(m6-3*m2*m4)*(1+x**3)/(1-x**3))
expected=(95*x**6+54*x**5+94*x**4+72*x**3+58*x**2+18*x+5)/(16*(1-x)**4*(1+x)**2*(1+x*x)*(1+x+x*x)**2)
assert s.cancel(res-expected)==0
assert s.limit(res*(1-x)**4,x,1)==s.Rational(11,32)
assert s.cancel((1+x*x)*res).subs(x,s.I).simplify()==27*s.I/64
print('independent symbolic cubic formula and poles PASS')
# Connected example formulas by summing elementary lag functions.
k2=s.Rational(1,2);k4=-s.Rational(3,8);k6=s.Rational(5,4)
m=k4/(1-x)**2/(1-x*x)+2*k2*k2/(1-x)**4
assert s.cancel(m-(1+7*x)/(8*(1-x)**4*(1+x)))==0
z=k6/(1-x*x)**3+12*k4*k2*(1+x*x)/(1-x*x)**4+8*k2**3*(1+4*x*x+x**4)/(1-x*x)**5
assert s.cancel(z-3*x*x*(1+3*x*x)/(2*(1-x*x)**5))==0
print('independent mixed and quadratic triple closed form PASS')
# Explicit cyclic pairings via perfect matching enumeration, independent of formula.
def matchings(ls):
    if not ls:yield [];return
    a,*rem=ls
    for b in rem:
        for M in matchings([u for u in rem if u!=b]):yield [(a,b)]+M
def conn(M,r):
    parts=list(range(r))
    def root(i):
        while parts[i]!=i:i=parts[i]
        return i
    for a,b in M:parts[root(a//2)]=root(b//2)
    return len({root(i) for i in range(r)})==1
for r in range(2,7):
    a=sum(conn(M,r) for M in matchings(list(range(2*r))))
    assert a==2**(r-1)*factorial(r-1)
    # beta identity by standard gamma half integer recurrence
    v=Q(comb(2*r-2,r-1),2**(r-1));assert a*v*Q(1,4)**r==Q(factorial(2*r-2),factorial(r-1)*4**r)
    print('connected pairings',r,a)
# Independent native-force Fourier via rational polynomial multiplication.
r4={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
def c(k,l):
    if l==0:return (2000*(abs(k)==7)+100*r4.get(k,0)-400*(k==0),5*(r4.get(k+1,0)-r4.get(k-1,0)))
    t=(-1)**(k%2)*r4.get(k,0);return -3*t,-4*l*t
raw={}
for k,l in product(range(-9,10),(-1,0,1)):
    a,b=c(k,l);z=(-(k-l)*b,(k-l)*a)
    if z!=(0,0):raw[k,l]=z
assert len(raw)==30
def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def T(v,k):
    a,b=v
    for j in range(abs(k)):a,b=3*a+(2 if k>0 else -2)*b,(4 if k>0 else -4)*a+3*b
    return a,b
hits=0;total=(0,0)
for i,j in product(range(-4,5),repeat=2):
    A={T(v,i):z for v,z in raw.items()};B={T(v,j):z for v,z in raw.items()}
    for v,z in A.items():
      for w,q in B.items():
        target=(-v[0]-w[0],-v[1]-w[1])
        if target in raw:
            hits+=1;total=add(total,mul(mul(z,q),raw[target]))
assert hits==426 and total==(124257120,0)
print('independent Fourier cubic exact',hits,total)
# Exact finite Dirichlet identity with arbitrary symmetric covariance.
def V(k,c):return sum((k-abs(j))*v for j,v in c.items() if abs(j)<k)
def cross(k,l,c):return sum((k-abs(j))*c.get(l+j,0) for j in range(1-k,k))
c={0:Q(5),1:Q(2),-1:Q(2),3:Q(-1,2),-3:Q(-1,2)}
cnt=0
for T0,n in product(range(1,41),repeat=2):
    # 2K_T minus translations by ±n; coefficient integral against c
    a=2*V(T0,c)-cross(T0,n,c)-cross(T0,-n,c)
    k,l=sorted((T0,n));b=2*V(k,c)-2*cross(k,l,c)
    assert a==b;cnt+=1
print('exact Dirichlet symmetric Fourier checks',cnt)
# Rational pressure guards
R=Q(1,10**19);sc=Q(1,10**12);ss=Q(1,10**9)
assert Q(200)**3*50000<800**4
K=10**11*2*R+Q(33,10)*10**6*2*sc+3000*2*ss
assert 100*K<Q('0.00127')
assert 9*Q('0.00127')/(1-Q('0.00127'))<Q(1,80)
for p,eps in [(3,'3.7e-35'),(4,'1.45e-25'),(5,'7.3e-16'),(6,'4.4e-6')]:
    assert Q('.06')*factorial(p)*10**(9*p)*Q(1,10**61-1)<Q(eps)
print('exact pressure polydisk and higher Cauchy guards')
