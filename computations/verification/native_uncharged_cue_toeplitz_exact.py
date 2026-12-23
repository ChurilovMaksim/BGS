"""Finite rational rank-one Toeplitz determinant check for full CUE reference."""
from fractions import Fraction as F

def require(c):
 if not c:raise AssertionError('rank-one Toeplitz product')
def det(M):
 a=[r[:] for r in M];d=F(1);N=len(a)
 for i in range(N):
  k=next((k for k in range(i,N) if a[k][i]),None)
  if k is None:return F(0)
  if k!=i:a[k],a[i]=a[i],a[k];d=-d
  p=a[i][i];d*=p
  for j in range(i+1,N):
   x=a[j][i]/p
   for k in range(i+1,N):a[j][k]-=x*a[i][k]
 return d
checks=0
for b,c,d,e in [(F(1,5),F(2,7),F(1,3),F(2,5)),(F(-1,4),F(2,9),F(3,8),F(-2,7)),(F(0),F(0),F(2,3),F(1,2)),(F(1,3),F(2,5),F(1,3),F(2,5))]:
 # φ = (1-bλ)(1-cλ^-1)/((1-dλ)(1-eλ^-1)).
 # Direct bilateral geometric Laurent series, not the triangular factorization.
 def geom(r):return (d**r if r>=0 else e**(-r))/(1-d*e)
 def coef(r):return (1+b*c)*geom(r)-b*geom(r-1)-c*geom(r+1)
 fp=lambda i:(F(1) if i==0 else (d-b)*d**(i-1) if i>0 else F(0))
 fm=lambda i:(F(1) if i==0 else (e-c)*e**(i-1) if i>0 else F(0))
 for n in range(1,13):
  T=[[coef(k-j) for k in range(n)] for j in range(n)]
  # This convention makes Tplus upper, Tminus lower; reverse order gives boundary at zero.
  prod=[[sum(fm(j-l)*fp(k-l) for l in range(n)) for k in range(n)] for j in range(n)]
  rank=[[(d-b)*(e-c)/(1-d*e)*e**j*d**k for k in range(n)] for j in range(n)]
  require(all(T[j][k]==prod[j][k]+rank[j][k] for j in range(n) for k in range(n)))
  expected=1+(d-b)*(e-c)*(1-(b*c)**n)/((1-d*e)*(1-b*c))
  require(det(T)==expected);checks+=1
print('PASS: independent bilateral rational coefficient and determinant replay',checks)
