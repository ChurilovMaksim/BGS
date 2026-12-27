if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from math import comb
import sympy as S
# 1082 binomial symmetry and literal atom
num=0
for L in range(1,30):
 for p in [F(i,13) for i in range(7)]:
  weights=[comb(L,k)*p**k*(1-p)**(L-k) for k in range(L+1)]
  assert sum(weights)==1
  assert weights[0]==(1-p)**L
  assert weights==list(reversed([comb(L,k)*(1-p)**k*p**(L-k) for k in range(L+1)]))
  num+=1
print('Bernstein controls',num)
# 1084 coefficient st of signed powers; no numerical differentiation
I=S.eye(2); X=S.Matrix([[0,1],[1,0]]); Z=S.diag(1,-1); Y=S.Matrix([[0,-S.I],[S.I,0]])
def mult(a,b):
 c={}
 for (i,j),A in a.items():
  for (k,l),B in b.items():
   if i+k<=1 and j+l<=1:
    key=(i+k,j+l);c[key]=c.get(key,S.zeros(2))+A*B
 return c
num=0
for U,B,E in product([X,Z,Y,(3*I+4*S.I*X)/5],[X,Y,Z,X+Z],[X,Y,Z,X+Y]):
 B1=U*B*U.H;D=B-B1
 for m in [-4,-3,-2,-1,1,2,3,4]:
  pol={(0,0):U,(1,0):S.I*D*U,(0,1):S.I*E*U,(1,1):-(D*E+E*D)*U/2}
  if m<0:pol={(0,0):U.H,(1,0):-S.I*U.H*D,(0,1):-S.I*U.H*E,(1,1):-U.H*(D*E+E*D)/2}
  v={(0,0):I}
  for _ in range(abs(m)):v=mult(v,pol)
  assert S.simplify(S.trace(v[(1,1)])-S.Rational(m,2)*S.trace(((B+B1)*E-E*(B+B1))*(U**m)))==0
  num+=1
print('signed Ward controls',num)
# 1085 exact Schur identity for closed diagonal +/-1 and rational aperture
num=0
J=S.Matrix([S.Rational(3,5),S.Rational(4,5)])
Q=S.Matrix([-S.Rational(4,5),S.Rational(3,5)])
for l1,l2,z in product([-1,1],[-1,1],[S.Rational(i,11) for i in range(-10,11)]):
 W=S.diag(l1,l2);G=(I-z*W).inv();M=J.T*G*J
 R=G-G*J*M.inv()*J.T*G
 ref=Q*(S.eye(1)-z*Q.T*W*Q).inv()*Q.T
 assert R==ref
 assert (1-z*z)*(J.T*G.T*G*J)==2*M-S.eye(1)
 num+=1
print('Schur Ward controls',num)
# 1086 polygon exact good clock enumeration and plant bound
num=0
for n in range(4,10):
 N=41**n; ell=__import__('math').isqrt(N)//100
 for d in list(range(20*((ell+19)//20),min(2*ell+20,20*((ell+19)//20)+2000),20)) + [20*(2*ell//20)]:
  nc=N-d
  L=20*((3*nc//4+10)//20)
  if L%41==0:L+=20
  small=nc-L
  if 2*L%small==0:L+=20;small=nc-L
  if L%41==0:L+=20;small=nc-L
  assert L%20==0 and L%41!=0 and 2*L%small!=0
  for s,expect in [(nc,[]),(L,[2*L]),(small,[])]:
   got=[j*s for j in range((5*N+4*s-1)//(4*s),7*N//(4*s)+1) if (j*s)%40==0 and (j*s)%41!=0]
   assert got==expect,(N,d,s,got,expect)
  num+=1
 # avoid enormous loop at high tower
 if num>2000:break
print('polygon controls',num)
# 1088 commutator identity, including noncommuting powers
num=0
for B,P in product([X,Z,Y,(3*I+4*S.I*X)/5],[X,Z,Y,(3*I+4*S.I*Z)/5]):
 assert S.simplify(S.trace(B*P*B.H*P-P*P)-S.trace((B*P-P*B)*(B.H*P-P*B.H))/2)==0
 num+=1
print('rare identity controls',num)
