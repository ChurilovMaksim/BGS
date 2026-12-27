if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as Q
from itertools import permutations,product
from math import factorial,isqrt

def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def power(x,n):
 a=(1,0)
 for _ in range(n):a=mul(a,x)
 return a
rows=[((12136,0),(-12648,0)),((12240,5),(12240,-117)),((12356,0),(-12700,0)),((12240,117),(12240,-5)),((12344,0),(-12472,0)),((12124,0),(-12420,0)),((-12560,-27),(-12560,107)),((-12560,-107),(-12560,27))]
M=[[add(power(a,j),power(b,j)) for j in range(1,9)] for a,b in rows]
# Direct Leibniz polynomial determinant rather than source elimination or exterior recurrences.
D=(0,0)
for p in permutations(range(8)):
 sg=(-1)**sum(p[i]>p[j] for i in range(8) for j in range(i+1,8)); v=(sg,0)
 for i,j in enumerate(p):v=mul(v,M[i][j])
 D=add(D,v)
assert D[1]==0
want=1831820813017781309194703338943081590243271028548296949738399159961596378090669749535540673879917369281092939205358877514137600000
assert D[0]==want
v=Q(D[0],2**8*32000**36)
err=251*factorial(8)*64*Q(1,48*(10**61-1))
assert Q(466,10**38)<v-err<v+err<Q(468,10**38)
print('independent 40320-term determinant agrees and literal-Cauchy margin',float(v),float(err))
# Exact fixed-point enumeration.
P=list(product(range(8),repeat=2))
S=lambda x:((3*x[0]+4*x[1])%8,(2*x[0]+3*x[1])%8)
P2=[x for x in P if S(S(x))==x]; P1=[x for x in P2 if S(x)==x]
cycles=[(x,S(x)) for x in P2 if x<S(x)]
zero=[(x,y) for x,y in cycles if x[0] in (0,4) and y[0] in (0,4)]
assert len(P2)==32 and len(P1)==4 and len(cycles)==14 and len(zero)==6
assert all(x[0] in (0,4) for x in P1)
print('fixed sets',len(P2),len(P1),len(cycles),len(zero))
# Grid bound arithmetic: 5^u >=1000(k+1), u<=5+k, 9/4001 * 5^(2u)>16uk+1.
for k in range(1,10001):
 u=0
 while 5**u<1000*(k+1):u+=1
 assert u<=5+k and Q(9,4001)*5**(2*u)>16*u*k+1
print('degree-net finite arithmetic sanity')
