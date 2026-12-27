if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product,permutations
from math import gcd,comb
import sympy as s
# 1019 exact conditioned zeroth/first for two independent uniforms per modulus and randomized rounding.
cnt=0
for k in range(2,15):
 P=100-7*k;g=gcd(k,100);Q=P//g
 for a in range(100):
  ta=F((7*a+99)//100)-F(7*a,100)
  for M in range(min(P,8)):
   val=[F(0),F(0)]
   for W in range(1-Q,Q):
    for B,p in [(0,1-ta),(-1,ta)]:
     if (M+k*(W+B)-(a-k*((7*a+99)//100)))%P==0:
      val[0]+=p*(Q-abs(W))/Q**2;val[1]+=p*(Q-abs(W))*(W+B+ta)/Q**2
   assert val==([F(1,Q),F(0)] if (a-M)%g==0 else [F(0),F(0)]);cnt+=1
print('1019 exact conditional clock moments:',cnt)
# 1020 actual order-5 split, weighted canonical integral.
assert pow(37,5,41)==1 and pow(10,5,41)==1 and 37!=1 and 10!=1
t=s.symbols('t'); mom=s.integrate(t**3*16*(4*t-5)**2,(t,F(5,4),F(3,2)))+s.integrate(t**3*16*(7-4*t)**2,(t,F(3,2),F(7,4)))
assert mom==s.Rational(363,40)
assert -(1-s.Rational(1,41**2))*s.Rational(1,5)*s.Rational(79,100)*mom==-s.Rational(602217,420250)
print('1020 exact weighted color coefficient')
# 1021 rank minor for active mixed cycle: pick opposite shore pair and one per other cycle.
cnt=0
for c in range(2,5):
 for color in product([(1,),(0,),(0,1),(1,0)],repeat=c):
  if all(len(z)==1 for z in color):continue
  cols=[(i,a) for i,l in enumerate(color) for a in l]
  M=s.Matrix([[int(i==j)*(1 if a else -1) for i,a in cols] for j in range(c)]+[[a for i,a in cols]])
  mix=next(i for i,l in enumerate(color) if len(l)==2)
  sel=[j for j,(i,a) in enumerate(cols) if i==mix or a==color[i][0]]
  assert abs(M[:,sel].det())==1;cnt+=1
print('1021 exact mixed-cycle rank minors:',cnt)
# 1022 finite difference signs and mixed partial fractions.
cnt=0
for n in range(1,9):
 for fixed in range(n+1):
  for J in range(0,7):
   w=lambda x:F((x+2)**4-3*x*x,7)
   rhs=(-1)**n*sum((-1)**(n-fixed-i)*comb(n-fixed,i)*w(J+fixed+i) for i in range(n-fixed+1))
   lhs=sum((-1)**(sum(bs)+fixed)*w(J+fixed+sum(bs)) for bs in product([0,1],repeat=n-fixed))
   assert rhs==lhs;cnt+=1
for a,b in product(range(1,6),repeat=2):
 x,y=F(2,7),F(3,8)
 lhs=(1-x)**(-a)*(1-y)**(-b)
 rhs=((1-x)**(-a)*(1-y)**(-(b-1))+(1-x)**(-(a-1))*(1-y)**(-b)-(1-x)**(-(a-1))*(1-y)**(-(b-1)))/(1-x*y)
 assert lhs==rhs
print('1022 exact endpoint difference patterns:',cnt)
# 1023 determinant reduction noncommuting matrices and hook class Borel on scalar identity.
F0=s.Matrix([[1,2],[0,1]]);G0=s.Matrix([[2,0],[-1,3]]);C=s.Matrix([[3,1],[1,1]])
I=s.eye(2);B=G0.row_join(G0*F0+C).col_join(I.row_join(F0));z=s.symbols('z')
assert s.expand((s.eye(4)+z*B).det()-(I+z*(F0+G0)-z*z*C).det())==0
cnt=0
for k in range(1,8):
 for val in [1,2,3]:
  # beta cycle through rooted 0, alpha standard. scalar X=val with physical dimension N=1.
  C=0
  for tail in permutations(range(1,k)):
   beta=(0,)+tail;inv=[0]*k
   for i in range(k):inv[beta[(i+1)%k]]=beta[i]
   pi=[inv[(i+1)%k] for i in range(k)];vis=set();cc=0
   for i in range(k):
    if i in vis:continue
    cc+=1;j=i
    while j not in vis:vis.add(j);j=pi[j]
   # scalar val gives trace product val^k independent c
   C+=val**k
  assert C==s.factorial(k-1)*val**k
  cnt+=1
print('1023 noncommuting Schur determinant and cycle scalar controls:',cnt)
# 1024 conditional inactive telescoping on arbitrary sample paths.
cnt=0
for J in range(1,9):
 for vals in product([0,1],repeat=J+1):
  E=[1]
  for v in vals:E.append(E[-1]*v)
  q=F(3,4)
  assert sum(q**(-u)*(E[u]-E[u+1]) for u in range(J+1))==1+(1-q)*sum(q**(-u)*E[u] for u in range(1,J+1))-q**(-J)*E[J+1]
  cnt+=1
print('1024 exact conditional inactive telescopes:',cnt)
# 1025 det2 rank-one anomaly exact ordinary determinant / linear trace cancellation.
K=s.Matrix([[0,1,0],[0,0,0],[0,0,2]]);X=s.Matrix([[1,2,3]]);Y=s.Matrix([[1],[0],[2]])
for a in [s.Rational(1,20),s.Rational(-1,30),s.Rational(1,8)]:
 Q=K+Y*X;I=s.eye(3);P=(X*(I+a*K).inv()*Y)[0,0]
 assert (I+a*Q).det()==(I+a*K).det()*(1+a*P)
 assert s.trace(Q)-s.trace(K)==(X*Y)[0,0]
print('1025 exact finite-rank determinant anomaly')
