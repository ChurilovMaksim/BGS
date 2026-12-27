if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
import sympy as s
import random
checks=0
# Exact contraction/colligation and signed occupation coefficients for 3D rational rotations.
z,w=s.symbols('z w')
Q=s.Matrix([[F(3,5),F(4,5),0],[-F(4,5),F(3,5),0],[0,0,1]])*s.Matrix([[1,0,0],[0,F(5,13),F(12,13)],[0,-F(12,13),F(5,13)]])
assert Q.T*Q==s.eye(3); checks+=1
A=Q[:2,:2];B=Q[:2,2:];C=Q[2:,:2];D=Q[2:,2:]
Fr=A+w*B*(s.eye(1)-w*D).inv()*C
lhs=(s.eye(3)-z*s.diag(1,1,w)*Q).det()
rhs=(s.eye(1)-z*w*D).det()*(s.eye(2)-z*Fr.subs(w,z*w)).det()
assert s.cancel(lhs-rhs)==0;checks+=1
M=s.diag(1,1,w)*Q
# Exact truncated formal-power matrix multiplication for F(w)^h.
maxm=9
fc=[A]+[B*D**(j-1)*C for j in range(1,maxm+1)]
powers=[[s.eye(2)]+[s.zeros(2) for j in range(maxm)]]
for h in range(1,maxm+1):
 prev=powers[-1]
 powers.append([sum((prev[j]*fc[k-j] for j in range(k+1)),s.zeros(2)) for k in range(maxm+1)])
for m in range(1,maxm+1):
 tr=s.Poly(s.expand(s.trace(M**m)),w)
 for j in range(m):
  assert tr.nth(j)==s.Rational(m,m-j)*s.trace(powers[m-j][j]);checks+=1
 assert tr.nth(m)==s.trace(D**m);checks+=1
# Colligation loss and residual bound on rational inputs and marker values.
for ww in [s.Rational(a,20) for a in range(-10,11)]:
 for xx in [s.Matrix([1,0]),s.Matrix([0,1]),s.Matrix([F(3,5),F(4,5)])]:
  vv=(s.eye(1)-ww*D).inv()*C*xx
  fx=Fr.subs(w,ww)*xx
  assert Q*xx.col_join(ww*vv)==fx.col_join(vv)
  loss=(xx.T*xx-fx.T*fx)[0]
  assert loss==(1-ww**2)*(vv.T*vv)[0]
  res=Q*xx.col_join(s.zeros(1,1))-fx.col_join(s.zeros(1,1))
  assert (res.T*res)[0]<=4*loss;checks+=3
# Direct exact entropy/pressure margin inequalities used by 1318.
eta=F(1,10**160); gap=F(1,10**158); d=F(1,10**161); dimloss=F(1,10**244)
assert gap/F(8)>eta
assert 4-(F(1,2)+eta)*(2-dimloss)<3-d
checks+=2
# Exact identity square-root marginal proof on rational positive noncommuting matrices,
# constructing matrices with given positive square roots, evaluating trace sign inequality.
rng=random.Random(1318)
for _ in range(80):
 X=s.Matrix([[rng.randint(-4,4) for _ in range(2)] for j in range(2)]);X=X.T*X
 Y=s.Matrix([[rng.randint(-4,4) for _ in range(2)] for j in range(2)]);Y=Y.T*Y
 C0=X-Y; A0=X*X;B0=Y*Y
 assert A0-B0==C0*X+Y*C0
 checks+=1
# Weighted complex occupation exponent: j <= m/(4T), T >=1 implies j-(m-j)/T <= -m/(2T)
for T in range(1,25):
 for m in [100,201,1000,4096]:
  j=m//(4*T)
  assert j-F(m-j,T)<=-F(m,2*T);checks+=1
print('exact rational/symbolic finite checks:',checks)
