if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import comb,factorial,gcd
from itertools import product
# 1026 exact moment polynomial integrated with independent piecewise primitive.
def integral_poly(poly,a,b):
 return sum(x*(b**(j+1)-a**(j+1))/F(j+1) for j,x in enumerate(poly))
def mul(a,b):
 out=[F(0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):out[i+j]+=x*y
 return out
f1=[0,0,400,-640,256];f2=[0,0,784,-896,256]
def moment(e):
 return integral_poly([0]*e+f1,F(5,4),F(3,2))+integral_poly([0]*e+f2,F(3,2),F(7,4))
J=[0,0]+[comb(2*l-2,l-1) for l in range(2,15)]
def powcoef(c,k):
 p=[1]
 for _ in range(c):p=mul(p,[0,0]+[comb(2*l-2,l-1) for l in range(2,15)])[:k+1] # overwritten below
 return p[k] if k<len(p) else 0
# J degree l has C_l; first list entries start degree2 as desired.
zero=F(0);one=F(0)
for k in range(2,15):
 for c in range(1,k//2+1):
  e=k-c-1
  zero+=F((-1)**k*factorial(k-1),factorial(c)*factorial(e)*(e+2))*powcoef(c,k)*(1-F(7*k,100))**e*moment(e)
 if k%2:
  one-=F(2*factorial(k-1)*comb(2*k-2,k-1),k*(k+1)*factorial(k-2))*(1-F(7*k,100))**(k-2)*moment(k-2)
assert zero==F(-2828362355715157829954577647813323,118082764800000000000000000000000)
assert one==F(-195359893817941587562211892356593,275251200000000000000000000000)
# exact D_l,r coefficient via direct binomial convolution and positive pole expression
n=0
for l,r,j in product(range(1,7),range(9),range(12)):
 A=sum((-1)**i*comb(l,i)*comb(j-i+r+l-1,l-1)*comb(j-i+l-1,l-1) for i in range(min(l,j)+1))
 B=(comb(r+l-1,l-1) if j==0 else sum(comb(r+l-1,l-1-h)*comb(l+h-1,h)*comb(j-1,h-1) for h in range(1,min(l-1,j)+1)))
 assert A==B
 n+=1
print("1026 independent zero and one cycle fractions",zero,one,"harmonic polynomial identities",n)
# 1028 repeat edge components, independent union-find.
n=0
for m in range(3,60):
 for L in range(1,m):
  for s in range(1,m):
   c=list(range(m))
   def root(i):
    while c[i]!=i:i=c[i]
    return i
   for i in range(L):
    a,b=root(i),root((i+s)%m);c[a]=b
   rank=m-len({root(i) for i in range(m)})
   assert 2*rank>=L
   n+=1
assert moment(-1 if False else 0)==F(361,60)
# integrate t*w(t)
assert integral_poly([0,400,-640,256],F(5,4),F(3,2))+integral_poly([0,784,-896,256],F(3,2),F(7,4))==4
print("1028 repeat graphs",n,"canonical integrals 4,361/60")
# 1030 exact divisor levels and rational grid distance to rails
p=41;n=0
for e in range(1,5):
 N=p**e
 # test enough finite exponent samples, full for e<=2
 for j in range(1,min(2*N,10000)+1):
  G=p**min(e,1+next((d for d in range(e) if j//5%p**(d+1)!=0),e)) if j%5==0 else 1
  T=1+sum((p**a-p**(a-1)) for a in range(1,e+1) if j%(5*p**(a-1))==0)
  assert G==T
  n+=1
 assert N%14==(-1)**e%14
 for v in range(min(N,10000)):
  assert min(abs(14*v-N),abs(14*v-N-14*N),abs(14*v-N+14*N))>=1
print("1030 conductor identity",n,"and rational-grid gap")
# 1031 pointwise cubic parity decomposition; Gaussian integer arithmetic complex via integer builtins exact for small values
n=0
for a,b,c,d in product(range(-3,4),repeat=4):
 x=complex(a,b);y=complex(c,d)
 def cub(z):return (z.real**2+z.imag**2)*z
 P=cub(x)+2*(y.real**2+y.imag**2)*x+y*y*x.conjugate()
 Q=cub(y)+2*(x.real**2+x.imag**2)*y+x*x*y.conjugate()
 assert cub(x+y)==P+Q and cub(x-y)==P-Q
 n+=1
print("1031 coherent parity cubic",n)
# 1032 v^2 double-zero identity and V trig coefficient exact in Laurent ring
def add(a,b):
 c=a.copy()
 for k,v in b.items():c[k]=c.get(k,0)+v
 return {k:v for k,v in c.items() if v}
def lm(a,b):
 c={}
 for j,v in a.items():
  for k,w in b.items():c[j+k]=c.get(j+k,0)+v*w
 return {k:v for k,v in c.items() if v}
# i*v = (z^4-z^-4-z^3+z^-3)/2
iv={4:F(1,2),-4:F(-1,2),3:F(-1,2),-3:F(1,2)}
assert {k:-v for k,v in lm(iv,iv).items()}==lm({0:F(1),7:F(1,2),-7:F(1,2)},{0:F(1),1:F(-1,2),-1:F(-1,2)})
print("1032 normalized rail factor exact Laurent identity")
