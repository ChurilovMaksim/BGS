if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import sympy as s
from fractions import Fraction as F
from math import gcd,log
from itertools import product
n=0
def ck(b):
 global n
 assert b
 n+=1
def eq(A,B):ck(all(s.simplify(x)==0 for x in A-B))
# Rational orthogonal unitary with fixed inside contraction.
Q=s.Matrix([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])/2
A=Q[:1,:1];B=Q[:1,1:];C=Q[1:,:1];D=Q[1:,1:]
I=s.eye(1);X=(I-A).inv()*B;S=D+C*X
eq(S.T*S,s.eye(3));eq(C*(I-A).inv(),S*X.T)
eq(Q-s.diag(I,S),(A-I).col_join(C)*I.row_join(-X))
for z0 in range(1,13):
 z=s.Rational(z0,15);H=(I-z*A).inv();J=H*(I-A)
 Sz=D+z*C*H*B;eq(Sz,S+(z-1)*S*X.T*J*X)
 T=I+z*(1-z)*J*X*(s.eye(3)-z*S).inv()*S*X.T
 ck(s.simplify((s.eye(4)-z*Q).det()-(I-z*A).det()*(s.eye(3)-z*S).det()*T.det())==0)
 eq(T.inv(),I-z*(1-z)*J*X*(s.eye(3)-z*Sz).inv()*S*X.T)
 eq(H.T*(I-z*z*A.T*A)*H,H+H.T-I)
for T in range(1,20):
 eq(sum((A**j*B*B.T*A.T**j for j in range(T)),s.zeros(1)),I-A**T*A.T**T)
 eq(sum((A.T**j*C.T*C*A**j for j in range(T)),s.zeros(1)),I-A.T**T*A**T)
# Prime-power root lift and exact order, primitive label orbit valuations
mu=119
ck(58**2%(41**2)==2 and mu**5%(41**2)==83)
for k in range(1,7):
 mod=41**k
 r=17
 for t in range(1,k):
  r=next(r+j*41**t for j in range(41) if (r+j*41**t)**2%(41**(t+1))==2)
 mu=(3+2*r)%mod
 order=5*41**(k-1)
 ck(pow(mu,order,mod)==1 and pow(mu,order//5,mod)!=1 and (k==1 or pow(mu,order//41,mod)!=1))
 ck(sum((41**(2*t)-41**(2*t-2))//(5*41**(t-1)) for t in range(1,k+1))==F(42,5)*(41**k-1))
# Exact marked 2x2 determinant occupancy identity checked via trace coefficients
w,z=s.symbols('w z')
Qsmall=s.Matrix([[F(3,5),F(4,5)],[-F(4,5),F(3,5)]])
A=Qsmall[0,0];B=Qsmall[0,1];C=Qsmall[1,0];D=Qsmall[1,1]
Fret=A+w*B*C/(1-w*D)
for m in range(1,10):
 p=s.Poly((s.diag(1,w)*Qsmall)**m .trace() if False else s.trace((s.diag(1,w)*Qsmall)**m),w)
 for j in range(m):
  ck(s.simplify(p.nth(j)-F(m,m-j)*s.series(Fret**(m-j),w,0,j+1).removeO().expand().coeff(w,j))==0)
# cone norm margins use lambda 3+2sqrt2 between rational brackets
ck(F(5828,1000)<3+2*s.sqrt(2)<F(5829,1000))
ck(F(1,2)/F(5828,1000)+F(15,1000)<F(115,1000))
ck(F(1,1)/F(5828,1000)+F(1,100)<F(21,100))
ck((F(1,2)+F(1,8))**2+F(1,64)==F(26,64))
# Static polar and row leverage identity for Q Hadamard prior.
print('exact guards:',n)
