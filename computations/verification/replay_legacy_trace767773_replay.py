if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import comb
# Exact moments of squared tent at 3/2.
def moment(k):
 return 2*16*sum(F(comb(k,j))*F(3,2)**(k-j)*F(1,4)**(j+1)*(F(1,j+1)-2*F(1,j+2)+F(1,j+3)) for j in range(0,k+1,2))
assert [moment(k) for k in (0,1,3,4)]==[F(8,3),F(4),F(363,40),F(46117,3360)]
assert 2*moment(3)/50==F(363,1000)
assert 2*moment(4)/2500==F(46117,4200000)
assert F(363,1000)*F(397,32)==F(144111,32000)>4
print('exact canonical moments and normalization')
# Exact signed area of leaf stair and ribbon triangles (constant density control).
def area(vertices):return sum(x*y2-y*x2 for (x,y),(x2,y2) in zip(vertices,vertices[1:]+vertices[:1]))/2
checks=0
for u,v,s,t in product(range(-3,4),repeat=4):
 # leaf stair horizontal/vertical through b -> c etc.
 verts=[(0,0),(u,0),(u,s),(v,s),(v,t),(0,t)]
 assert area(verts)==(u-v)*s+v*t
 assert F(u*t-v*s+u*s+(v-u)*(t-s)+v*t,2)==(u-v)*s+v*t
 checks+=1
print('exact six-edge areas and affine ribbon areas',checks)
# Translation recovery from free clock gaps under arbitrary root clocks.
checks=0
for m in range(60,181):
 lo=(7*m+24)//25;hi=3*m//10
 for d1 in range(lo,hi+1):
  for d2 in range(lo,hi+1):
   d3=m-d1-d2
   for c in (0,m//3,m-1):
    vals=sorted((c,(c+d2)%m,(c+d1+d2)%m))
    gaps=[(vals[(i+1)%3]-v)%m for i,v in enumerate(vals)]
    ix=max(range(3),key=lambda i:gaps[i])
    assert gaps[ix]==d3 and gaps.count(d3)==1 and vals[(ix+1)%3]==c
    assert gaps[(ix+1)%3]==d2 and gaps[(ix+2)%3]==d1
    checks+=1
print('exact free clock translation recovery',checks)
# Fixed pulse telescope for variable expansion factors 5<lambda<6.
def pulse(x):return max(F(0),min(F(1),x-1))
checks=0
for seq in product((F(51,10),F(11,2),F(59,10)),repeat=4):
 for x in (F(1,1000),F(1,121),F(1,20)):
  a=x;total=F(0)
  for lam in seq:
   total+=pulse(lam*a)-pulse(a);a*=lam
  assert total==pulse(a)-pulse(x)
  checks+=1
print('exact variable expansion pulse telescopes',checks)
# Exact volume Jacobian log measures plus conditional area scales.
for P in range(1,25):
 for k in range(1,31):
  y=F(k,32);delta=F(7,11)
  # D' = P(1-y), v'=Py, det derivative = P
  logjac=F(P)/(P*(1-y)*P*y)
  conditional=(1-y)*y*delta**4
  assert logjac*conditional==delta**4/P
print('exact skew volume Jacobian',24*30)
# Check decay exponents including free-time extra N and disjoint collars.
assert 4*F(1,100)-F(49,200)==-F(41,200)
assert F(1)+F(13,200)-F(1,4)==F(163,200)
assert F(26,25)-3<0 and F(26,25)-6<0
print('exact error exponents and collar decay')
