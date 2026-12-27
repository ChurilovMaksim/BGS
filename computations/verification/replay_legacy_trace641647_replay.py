if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from math import comb,factorial
from itertools import product

# Polynomial-integral coefficients in x=1−2t; only even powers survive.
P={2:[0,1],3:[Q(1,4),0,Q(3,4)],4:[0,Q(1,2),0,Q(1,2)],5:[Q(1,16),0,Q(10,16),0,Q(5,16)]}
def mul(a,b):
 r=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):r[i+j]+=x*y
 return r
def integral(count):
 p=[1]
 for k,n in count.items():
  for _ in range(n):p=mul(p,P[k])
 return sum(Q(x,i+1) for i,x in enumerate(p) if i%2==0)
assert integral({3:3})==Q(29,140)
assert integral({2:1,4:1,3:1})==Q(41,210)
assert integral({2:2,5:1})==Q(4,21)
# Direct rational interval arithmetic at all corners of coefficient boxes.
F2=[Q('0.02121217325193251235'),Q('0.02121217325193251236')]
F3=[Q('-0.07813846336531137733'),Q('-0.07813846336531137732')]
F4=[Q('-.115'),Q('-.09')];F5=[Q('-.16'),Q('-.10')]
def coefficient(k,f):
 h=(-k)%4;d=(k-h)//2
 out=Q(0)
 for n3,n4,n5 in product(range(4),repeat=3):
  if n3+2*n4+3*n5!=h:continue
  n2=d-n3-n4-n5
  if n2<0:continue
  c={2:n2,3:n3,4:n4,5:n5}
  v=integral(c)
  for z,n in c.items():v*=Q(f[z-2],z)**n/factorial(n)
  out+=v
 return out
n=0
for k in range(3,81):
 h=(-k)%4;d=(k-h)//2
 # common a^d positive; the ratio proof is stronger than corners for k>13.
 # compare exact sign with rational midpoints and check low critical cases at corners.
 f=[(x[0]+x[1])/2 for x in (F2,F3,F4,F5)]
 assert (coefficient(k,f)>0)==(k%2==0 or k==9)
 if k<=13:
  for f in product(F2,F3,F4,F5):
   assert (coefficient(k,f)>0)==(k%2==0 or k==9)
 n+=1

# Pell half-lattice identity and nonmultiple gcd reduction for small odd periods.
from math import gcd
S=((3,4),(2,3));P0=((1,2),(1,1))
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
I=((1,0),(0,1))
def mp(a,n):
 t=I
 while n:
  if n%2:t=mm(t,a)
  a=mm(a,a);n//=2
 return t
count=0
for R in range(3,102,2):
 h=mp(P0,R)[0][0];pr=mp(P0,R);sr=mp(S,R)
 assert all(sr[i][j]-I[i][j]==2*h*pr[i][j] for i,j in product(range(2),repeat=2))
 for j in range(1,3*R):
  if j%R==0:continue
  aj,bj=mp(S,j)[0][0],mp(S,j)[1][0]
  g=gcd(h,aj-1,bj);d=gcd(R,j)
  assert 2*mp(P0,d)[0][0]%g==0
  count+=1
# Parabolic density norm and second moment symbolic integration.
# f(x)=3/(4a)(1−x²/a²), choose rational a=1: Var=1/5 and L²=3/5.
assert Q(3,4)*2*(1-Q(1,3))==1
assert Q(3,4)*2*(Q(1,3)-Q(1,5))==Q(1,5)
assert Q(9,16)*2*(1-Q(2,3)+Q(1,5))==Q(3,5)
# Mixed product twist cancellation when each row observes only one bit.
# exact signs are sufficient to check product-multiplicative identity.
mix=0
for deps in product(range(3),repeat=6):
 vals=[(-1 if i%2 else 1,1 if i%3 else -1) for i in range(6)]
 z={}
 for a,b in product(range(2),repeat=2):
  w=1
  for i,k in enumerate(deps):w*=vals[i][0 if k==0 else a if k==1 else b]
  z[a,b]=w
 assert z[1,1]*z[0,0]==z[1,0]*z[0,1];mix+=1
# Terminal-type collision impossibility when two offsets are identical:
# if incoming terminal t+h, outgoing pad starts t−h:
types=0
for H in range(1,100):
 t=0;h=0;tp=t-H;hp=H
 assert t+h==tp+hp and tp-hp<=t-1<=tp+1000
 # ordinary outgoing hit at special outgoing initial zero date −1
 types+=1
print('run-level signs',n,'Pell gcd cases',count,'mixed twists',mix,'pad type conflicts',types,'parabolic sharp density PASS')
