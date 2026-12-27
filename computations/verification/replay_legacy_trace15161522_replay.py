if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import gcd
import sympy as S
# 1516: full rational Weyl cubic invariant, no floating coefficients
r={0:F(1)}
for b,c in [(1,F(1,2)),(6,F(-1,4)),(7,F(-1,2)),(8,F(-1,4))]:r[b]=r[-b]=c
coeff={}
for b in range(-9,10):
    re=4000*(F(abs(b)==7,2)+r.get(b,F(0))/10-F(b==0,10))
    im=-20*(r.get(b-1,F(0))-r.get(b+1,F(0)))
    if re or im:coeff[0,b]=(int(re),int(im))
    for a in [-1,1]:
       q=r.get(b,F(0))*20
       if q:coeff[a,b]=(int(-3*q/5),int(-4*a*q/5))
assert len(coeff)==32
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
P=defaultdict(lambda:[0,0]); count=0
for u,v in product(coeff,repeat=2):
    w=(-u[0]-v[0],-u[1]-v[1])
    if w not in coeff:continue
    z=mul(mul(coeff[u],coeff[v]),coeff[w]); k=u[0]*v[1]-u[1]*v[0]
    P[k][0]+=z[0];P[k][1]+=z[1];count+=1
P={k:F(x,4000**3) for k,(x,y) in P.items() if x or y}
expected={0:F(-10920,800000)}
for k,v in [(1,9),(6,3),(7,-81),(8,3)]:expected[k]=expected[-k]=F(v,800000)
assert P==expected, (P,expected)
print('cubic Weyl triples',count)
for N in [41,1681,68921]:
    stable=0
    for t in range(1,N):
        if t%41==0:continue
        if {k%N:v for k,v in expected.items()}=={(k*t)%N:v for k,v in expected.items()}:stable+=1
    assert stable==2
print('support stabilizer at three dimensions',3)
assert F(6920,141056)>F(49,1000)
# 1519: rational diameter and packet bounds
assert F(5,1000)*F(355,1000)>F(4,100)**2
assert F(4,1000)*F(464,1000)>F(4,100)**2
assert F(895,1000)+F(3592,100000)*F(261,262)>F(93078,100000)
assert F(11,10)-F(56,2*41**3)>F(109959,100000)
assert F(93078+109959,100000)>F(203,100)
assert 1-F(1,2)*(F(22,49))**2>F(899,1000)
assert F(1,3)-F(4,40*41**2)>F(33,100)
print('strict rational diameter and unit fraction margins',7)
# 1517 exact central collision subtraction for arbitrary complex integer fields on Z/D.
count=0
for D in [3,4,5]:
 for z in product([0,1,1j],repeat=D):
    total=0; distinct=0; opp=0
    for a,b,c,d in product(range(D),repeat=4):
      if (a+b-c-d)%D:continue
      term=z[a]*z[b]*(z[c]*z[d]).conjugate()
      total+=term
      if len({a,b,c,d})==4:distinct+=term
      if (a==c and b==d) or (a==d and b==c):opp+=term
    A=sum(x*x.conjugate() for x in z)
    assert opp==2*A*A-sum((x*x.conjugate())**2 for x in z)
    count+=1
print('exact central opposite-collision identity',count)
# 1517 and 1520 strict contour margins with rational pi bounds.
assert F(314159,100000)*2*F(275,1000)>F(1657,1000)
assert F(314159,100000)*F(54,100)-F(1593,1000)-F(25,100000)>F(8,100)
assert F(4)*F(27,100)**2/(F(25,10)*F(35,10))<F(34,1000)
assert 2*F(22,7)**2*F(35,10)**2/10**6<F(25,100000)
print('contour and near-area margins',4)
# 1518 schedule macroscopic ranges and rooted corridor
count=0
for m in [41,82,123,164]:
 for a1,a2,d in product(range((m+3)//4,m//3+1),range((m+3)//4,m//3+1),range((m+4)//5,m//4+1)):
    assert min(a1,a2,d,m-a1-d,m-a2-d)>=F(m,5)
    count+=1
print('cross-source schedule corridor',count)
# 1521 finite algebra parity and exact vacuum-return cancellation
t=S.Symbol('t')
P=S.diag(1,0,0); Q=S.eye(3)-P; parity=S.diag(1,1,-1)
E0=S.Matrix([[1,F(1,8),0],[0,F(1,3),0],[0,0,F(1,4)]])
E1=S.Matrix([[0,0,1],[0,0,2],[1,3,0]])
assert parity*E0*parity==E0 and parity*E1*parity==-E1
A=E0+t*E1
for l in range(2,9):
   x=S.expand((P*A*(Q*A)**(l-1)*P)[0,0])
   assert x.coeff(t,0)==0 and x.coeff(t,1)==0
print('formal connected even/odd return checks',7)
# 1522 monodromy quotient index and no nontrivial sheet divisor.
B=S.Matrix([[3,-2],[-4,3]])
assert int((B-S.eye(2)).det())==-4
for n in range(1,101):assert gcd(41**n,4)==1
print('prime power coprimality checks',100)
