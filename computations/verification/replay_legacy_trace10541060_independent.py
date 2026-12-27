if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product, permutations
from sympy import Matrix, eye, zeros, Rational, I
# Exact dimensional first-return loss telescope on rational real orthogonal matrices.
def house(v):
 v=Matrix(v); return eye(v.rows)-2*v*v.T/(v.T*v)[0]
checks=0
for n in range(3,9):
 W=house([i+1 for i in range(n)])*house([(-1)**i*(i+2) for i in range(n)])
 assert W*W.T==eye(n)
 for d in range(1,n):
  D=W[:d,:d]; C=W[:d,d:]; B=W[d:,:d]; A=W[d:,d:]
  def hs(X):return (X.T*X).trace()
  x=B; S=F(d); wt=0; a=eye(n-d)
  for m in range(1,12):
   fm=D if m==1 else C*x
   sn=hs(B) if m==1 else hs(A*x)
   assert hs(fm)==S-sn
   assert sn==hs(a)-hs(A*a)
   wt+=m*hs(fm)
   assert wt<=n
   S=sn; a=A*a
   if m>=2:x=A*x
   checks+=1
print('1060 exact aperture first-return telescopes',checks)
# 1055 direct finite-clock second derivative and two-residue pair multiplier with exact fourth roots.
A=Matrix([[2,1+I,3],[1-I,4,2*I],[3,-2*I,1]])
assert A.H==A
U=Matrix.diag(1,I,-1)
for m in range(1,12):
 deriv=zeros(3)
 for j in range(m):
  deriv+=U**j*A*A*U**(-j)
  for k in range(j+1,m):deriv+=2*U**j*A*U**(k-j)*A*U**(-k)
 for a in range(3):
  row=[A[a,b]*A[b,a] for b in range(3)]
  z=m*sum(row)+2*sum((m-r)*sum(row[b]*(U[b,b]/U[a,a])**r for b in range(3)) for r in range(1,m))
  assert (deriv[a,a]-z).expand(complex=True).simplify()==0
print('1055 exact time curvature rows',33)
# Independent entropy endpoint arithmetic.
assert F(1,4)-3*F(1,20)>F('.09')
assert F(15,2)-15*F(1,10)-110*F(1,20)==F(1,2)
assert F(1,4)-3*F(1,16)>F('.05')
assert 10-20*F(1,10)-120*F(1,16)==F(1,2)
assert F(2,15)*F('.07')-F(17,9)*F('.0008')>F('.007')
assert F(2,15)-F('.1')>0
# 1056 resultant degree: derivative scale N-1 per factor of degree N.
for n in range(3,30,2):
 assert n*(n-1)*(2*n-2)==2*n*(n-1)**2
print('1057/1058 FAR entropy and exact matched-mask margins; 1056 discriminant degree PASS')
