if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from math import factorial
p=41
def r(k):return {0:4,1:2,7:-2,6:-1,8:-1}.get(abs(k),0)
g={}
for k in range(-9,10):
 for c in (-1,0,1):
  z=(2000*(abs(k)==7)+100*r(k)-400*(k==0),5*(r(k+1)-r(k-1))) if c==0 else (-3*(-1)**k*r(k),-4*c*(-1)**k*r(k))
  if z!=(0,0):g[k,c]=tuple(int(a) for a in z)
assert len(g)==32
d={v:F(x*x+y*y,2*4000**2) for v,(x,y) in g.items()}
for (u,x) in [((1,-1),(1,1)),((-1,1),(-1,-1))]:
 d[x]+=F(g[x][0]*g[u][0]+g[x][1]*g[u][1],4000**2)
assert min(d.values())>0 and 2*sum(d.values())==F(1650797,4000000)
assert all((a+pow(17,-1,41)*b)%41 and (a-pow(17,-1,41)*b)%41 for a,b in d)
# Exact pi brackets from alternating Machin arctangent.
def atan(x,k):return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(k+1))
pl=16*atan(F(1,5),9)-4*atan(F(1,239),8)
pu=16*atan(F(1,5),8)-4*atan(F(1,239),9)
assert F(314159,100000)<pl<pu<F(314160,100000)
def poly(x,last):return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(last+1))
cos_lo=[];cos_hi=[]
for r0 in range(p):
 k=min(r0,p-r0)
 xlo=2*F(314159,100000)*k/p
 xhi=2*F(314160,100000)*k/p
 assert xhi<pl or k==0
 cos_lo.append(poly(xhi,7))
 cos_hi.append(poly(xlo,8))
def tt(v):return ((3*v[0]+2*v[1])%p,(4*v[0]+3*v[1])%p)
def orbit(v):
 a=[]
 for _ in range(5):a.append(v);v=tt(v)
 assert v==a[0]
 return a
mins=set(orbit((19,0))+orbit((22,0)))
L=[];U=[]
for a in range(p):
 for b in range(p):
  if not (a or b):continue
  vv=(a,b)
  coeff=[(w1*y-w2*x)%p for x,y in orbit(vv) for w1,w2 in d]
  w=list(d.values())*5
  lo=2*sum(q*(1-cos_hi[k]) for q,k in zip(w,coeff))/5
  hi=2*sum(q*(1-cos_lo[k]) for q,k in zip(w,coeff))/5
  assert lo<=hi
  if vv in mins:
   assert F(68170,10**6)<lo<hi<F(68172,10**6)
   L.append(lo);U.append(hi)
  else:assert lo>F(88360,10**6)
assert len(mins)==len(L)==10
assert min(L)==max(L) and min(U)==max(U)
assert (1-F(17,41))*F(1650797,4000000)>F(24,100)>F(68172,10**6)
print("exact lambda_* bracket:",float(L[0]),float(U[0]),"minimizer orbit size",len(mins),"all other conductor-41 modes > .088360")


