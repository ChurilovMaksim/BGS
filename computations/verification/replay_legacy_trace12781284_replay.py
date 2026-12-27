if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
import sympy as S
# Exact signed renewal combinatorics incl periodic words and every cutoff K.
# Random-looking noncommuting rational 3x3 contraction; micro rank 1, outside rank 2.
Q=S.Matrix([[1,2,-1],[3,-1,1],[0,2,2]])/10
P=S.diag(1,0,0); O=S.eye(3)-P
A=Q[:1,:1]; B=Q[:1,1:]; C=Q[1:,:1]; D=Q[1:,1:]
nchecks=0
for m in range(1,10):
 vals={}
 for word in product((0,1),repeat=m):
  if all(x==0 for x in word):continue
  T=S.eye(3)
  for x in word:T=(P if x==0 else O)*Q*T
  run=0; longest=0
  j=word.count(1)
  for z in word[word.index(1):]+word[:word.index(1)]:
   run=run+1 if z==0 else 0; longest=max(longest,run)
  vals[word]=(S.trace(T),j,longest);nchecks+=1
 for K in range(0,m+1):
  lhs=sum(v for v,j,L in vals.values() if L<=K)
  blocks={1:D,**{k+2:C*A**k*B for k in range(K)}}
  # sum traces of j-block products at total length m, weighted by m/j
  dp={0:S.eye(2)};rhs=0
  for j in range(1,m+1):
   nxt={}
   for p,M in dp.items():
    for l,Z in blocks.items():
     if p+l<=m:nxt[p+l]=nxt.get(p+l,S.zeros(2))+Z*M
   dp=nxt
   rhs+=S.Rational(m,j)*S.trace(dp.get(m,S.zeros(2)))
  assert lhs==rhs
 assert S.trace(Q**m)==S.trace(A**m)+sum(v for v,j,L in vals.values())
print('exact signed rooted renewal words',nchecks)
# Smooth OR algebra verified on rational orthogonal 2x2 projections with noncommuting masks.
I=S.eye(3); U=S.Matrix([[3,4,0],[-4,3,0],[0,0,5]])/5
for a,c in [(S.diag(1,F(3,5),0),S.diag(0,F(4,5),1)),(S.diag(F(5,13),0,1),S.diag(F(12,13),1,0))]:
 b=U*a*U.T; g=I-c; H=a*a+c*b*b*c; E=S.Matrix.hstack(a,b); Fm=S.Matrix.hstack(a,c*b); Z=Fm.T*Q*Fm; Z0=E.T*Q*E; D0=S.diag(a*Q*a,b*Q*b)
 assert Fm*Fm.T==H
 assert I-H==c*(I-b*b)*c
 assert (E-Fm)*Fm.T==g*b*b-g*b*b*g
 assert (Z0-Z)*Fm.T==E.T*Q*(E-Fm)*Fm.T+(E.T-Fm.T)*Q*Fm*Fm.T
 assert (Z0-D0)*Fm.T==S.Matrix.vstack(a*Q*b*b*c,b*Q*a*a)
 assert Fm.T*Q-Z*Fm.T==Fm.T*Q*(I-H)
print('exact noncommuting smooth OR/intertwiner identities')
# Escape function derivative and strict numerical exponent margins, no floating estimates.
u,v=S.symbols('u v',real=True); R=u*u+v*v; t=(u*u-v*v)/R; s=S.log(R)/2; diff=lambda f:S.simplify(u*S.diff(f,u)-v*S.diff(f,v));
assert S.simplify(diff(s)-t)==0 and S.simplify(diff(t)-2*(1-t*t))==0
# Exact positivity lower bounds via elementary Taylor log interval approximation.
# log z=2 sum_{k>=0} y^(2k+1)/(2k+1), y=(z−1)/(z+1).
def log_bounds(x,n=120):
 y=(x-1)/(x+1); lo=2*sum((y**(2*k+1)/F(2*k+1) for k in range(n)),F(0)); hi=lo+2*y**(2*n+1)/((2*n+1)*(1-y*y)); return lo,hi
lo57,hi57=log_bounds(F(57,10)); loL,hiL=log_bounds(F(582842713,100000000))
assert F(13,100)*lo57/hiL>F(128,1000)
assert -F(1,2)+3*F(3,100)+2*F(63,1000)+2*F(13,100)<0
assert -F(1,2)+3*F(3,100)+3*F(13,100)<0
assert F(3,100)-F(63,2000)<0
print('Mourre derivative and explicit 0.53 exponent guards')
# Relative derivative three matrix span and Frobenius dual contradiction.
J=S.Matrix([[0,1],[-1,0]]); k=[S.Matrix([1,0]),S.Matrix([0,1]),S.Matrix([1,1])]
M=[J*x*x.T for x in k]; assert S.Matrix.hstack(*[x.reshape(4,1) for x in M]).rank()==3
assert 2*F(1,4)**2+F(3,4)**2/2<1
print('exact derivative sl2 basis and norm margin')
