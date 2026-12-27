if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
import itertools as it, math, random
# exact (2pi)^4 scaled 2x2 grade-four spectrum discriminant.
a=F(33201,1024000000000000); ai=F(1323,64000000000000)
b=F(-25823,153600000000000); bi=F(-343,3200000000000)
mod2=b*b+bi*bi-a*a-ai*ai; imag2=bi*bi-a*a-ai*ai
assert imag2>0
# modest rational pi enclosure enough to certify source isolation radii
piL,piU=F(314159,100000),F(314160,100000)
assert F(3,10**7)**2<(2*piL)**8*mod2 and (2*piU)**8*mod2<F(31,10**8)**2
assert (2*piL)**8*4*imag2>F(3,10**7)**2
assert 6*3000**5*F(1,10**80)*F(34,10)*10**60<F(51,1000)
assert 6*3000**9*F(1,10**80)<F(12,10)*F(1,10**48)
ma=F(32747385534148057004551,78993058924161992954307)
mb=F(41101795207422555659666,99145518878847354461411)
assert mb.numerator*ma.denominator-ma.numerator*mb.denominator==1
assert ma.denominator+mb.denominator>10**23
print('exact grade-four discriminant and Farey denominator guards',imag2)
# exact block comparator algebra with 2 x 2 rational blocks on random fixtures
def mm(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def add(A,B):return [[x+y for x,y in zip(r,s)] for r,s in zip(A,B)]
def scale(A,s):return [[x*s for x in r] for r in A]
def block(A,B,C,D):return [r+s for r,s in zip(A,B)]+[r+s for r,s in zip(C,D)]
I=[[F(1),F(0)],[F(0),F(1)]];O=scale(I,0)
rng=random.Random(565); count=0
for _ in range(300):
 H,L,M,N=[[[F(rng.randrange(-5,6)) for _ in range(2)] for _ in range(2)] for k in range(4)]
 a,b=H[0];c,d=H[1];det=a*d-b*c
 if det==0:continue
 Hi=scale([[d,-b],[-c,a]],1/det);G=mm(M,Hi);S=add(N,scale(mm(G,L),-1))
 e=F(1,13);beta=e*e
 T=block(scale(H,e),scale(L,beta),O,scale(S,beta))
 got=mm(mm(block(I,O,G,I),T),block(I,O,scale(G,-1),I))
 want=block(add(scale(H,e),scale(mm(L,G),-beta)),scale(L,beta),add(scale(M,e),scale(mm(N,G),-beta)),scale(N,beta))
 assert got==want;count+=1
print('exact graded comparator identities',count)
# exact pointwise 2D bracket rule over rational upper/lower samples
count=0
for a,b in it.product((0,1),repeat=2):
 for da,db,ea,eb in it.product([F(i,3) for i in range(7)],repeat=4):
  ua,ub=a+da,b+db;la,lb=a-ea,b-eb
  u=ua*ub;l=u-(ua-la)*ub-ua*(ub-lb)
  assert l<=a*b<=u;count+=1
print('exact signed bracket identities',count)
# exact Lyapunov line determinant mesh identity
T=(3,2,4,3)
mul=lambda A,B:tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
mv=lambda A,v:(A[0]*v[0]+A[1]*v[1],A[2]*v[0]+A[3]*v[1])
q=lambda v:v[0]*mv(T,v)[1]-v[1]*mv(T,v)[0]
P=(1,0,0,1);count=0
for m in range(1,31):
 P=mul(P,T);A=(P[0]-1,P[1],P[2],P[3]-1)
 det=A[0]*A[3]-A[1]*A[2]
 for v in it.product(range(-10,11),repeat=2):
  if v==(0,0):continue
  assert q(v)!=0 and q(mv(A,v))==det*q(v);count+=1
print('exact mesh alias determinant identities',count)
assert 3500**2*8*6*21**4 < (2*10**7)**2
assert F(20,21)+2*10**7*F(1,10**10) <=F(24,25)
assert F(2250,9)/(1-F(2250,10**10))<500
print('exact first-adjoint norm guards')
