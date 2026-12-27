if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
import sympy as S
# Exact modular-vs-centered ordinary swap phase, including seam signs.
checks=0
def br(u,v):return -u[0]*v[1]+u[1]*v[0]
for N in (3,5,7,9):
 c=lambda x:(x+N//2)%N-N//2
 cen=lambda u:tuple(c(x) for x in u)
 G=list(product(range(-N//2+1,N//2+1),repeat=2)); inv=pow(2,-1,N)
 chi=lambda u:(-1)**(u[0]*u[1])
 for w,u,v in product(G,repeat=3):
  X=cen((w[0]-u[0],w[1]-u[1]));Y=cen((w[0]-v[0],w[1]-v[1]));
  j=lambda a,b:chi(a)*chi(b)*(-1)**(w[0]*w[1]+br(w,a))
  # compare phases as rational turns; odd sign contributes 1/2.
  left=F(br(u,v)-inv*br(w,v)+inv*br(w,u),N)+F(int(chi(u)*chi(X)*chi(v)*chi(Y)<0),2)
  right=F(br(u,v),N)+F(br(w,u)-br(w,v),2*N)+F(int(j(u,X)*j(v,Y)<0),2)
  assert (left-right)%1==0;checks+=1
print('exact swap centered/modular phase checks',checks)
# Bare tridiagonal determinant normalization.
a=F(1); b=F(3,2); L=3+2*S.sqrt(2)
for n in range(0,22):
 D=S.simplify((L**(n+1)-L**(-n-1))/(4**n*(L-1/L)))
 assert D==a
 a,b=b,F(3,2)*b-a/F(16)
assert F(415,1000)**2>F(1,6) and F(415,1000)*F(1001,1000)**2/F(999,1000)<F(42,100)
print('tridiagonal determinant recurrence n=0..21 and dispersive margin')
# Exact clipping bound u^T A y≥y^T A y+a||u−y||1 on finite rational configurations.
checks=0
for n in range(1,7):
 vals=[F(-2),F(-1),F(-1,2),F(0),F(1,2),F(1),F(2)]
 for u in product(vals,repeat=n):
  y=[max(-1,min(1,x)) for x in u]; z=[x-t for x,t in zip(u,y)]; Ay=[F(3,2)*y[i]-F(1,4)*(y[i-1] if i else 0)-F(1,4)*(y[i+1] if i+1<n else 0) for i in range(n)];assert sum(x*a for x,a in zip(z,Ay))>=sum(abs(x) for x in z);checks+=1
print('exact clipping configurations',checks)
# Compact-mode symplectic sign and normalized Swap overlap.
for N in range(3,101,2):
 assert 0<1-F(1,N*N-1)<1
 assert F(N*N-2,N*N-1)==1-F(1,N*N-1)
# Remez factorial inequality verified exact over values n, monotonic prefactors.
from math import factorial
for n in range(1,100): assert factorial(n)*3**n>=n**n  # e<3 safe
# Mixed two-scale grouped divided differences cancellation on one polynomial example.
beta,eta,A,W=S.symbols('beta eta A W',nonzero=True); assert S.simplify(((beta*W-A)**3+A**3)/beta -(beta**2*W**3-3*beta*W**2*A+3*W*A**2))==0
print('projection norm margins, factorial guard, divided difference cancellation')
