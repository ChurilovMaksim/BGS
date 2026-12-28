from fractions import Fraction as F
from itertools import product
def require(x,msg):
 if not x:raise RuntimeError(msg)
# Rational balancing of Gibbs bound, no continuity claim.
for t in range(1,31):
 d=F(1,t); W=d**3; B=1/d
 require(W<=d and B*W/d==d and 1/B==d,'transport balancing')
# Exact extreme high-target three-slot gate independent from registered script.
R={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
S={(k,0) for k in range(-9,10) if k and (R.get(k,0) or R.get(k+1,0)-R.get(k-1,0))}
S|={(k,l) for k in R for l in [-1,1]}
require(len(S)==32,'support')
for N in [41,1681]:
 for r in (1,2):
  require(not any(sum(v[0] for v in w)%N==24%N and sum(v[1] for v in w)%N==2%N for w in product(S,repeat=r)),'lower alias')
 cross=[]
 for w in product(S,repeat=3):
  if len({(v[0]%2,v[1]%2) for v in w})==3 and all(v[0]%2 or v[1]%2 for v in w) and sum(v[0] for v in w)%N==24%N and sum(v[1] for v in w)%N==2%N:
   cross.append(w)
 require(len(cross)==6,'cross words')
print('exact support, lower alias, 6 cross words at two dimensions PASS')
# Coordinate orientation and robust wrap sign for odd obstruction
checks=0
for N in (101,251,1001):
 for x,y in product(range((N+3)//4,3*N//10+1),range(N//20+1)):
  for vx,vy in product((-1,0,1),repeat=2):
   a,b=3*x+2*y+vx,4*x+3*y+vy
   q=((a+N//2)//N,(b+N//2)//N)
   require(q==(1,1),'wrap');checks+=1
print('exact robust wrap sign:',checks)
# Rational source bounds 1780
require(50000*40000**7<10**37,'recursive bound')
require(F(2**36*4*10**39,3)<10**50,'polynomial root bound')
require(F(9,6)*(7*54)**3*3*F(51,1000)**2<10**6,'cubic sensitivity')
require(F(57,10)*(700**3*100*F(1,10**80)+20*10*10**6*F(1,10**80))<F(2,10**69),'error bound')
print('exact high-tower inverse constants PASS')
