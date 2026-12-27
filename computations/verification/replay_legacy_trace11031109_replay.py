if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
# graph crossing normalized scaling, row mass exact
num=0
for z in product(range(-2,3),repeat=3):
 for x,y,w in product(range(3),repeat=3):
  A=[[0,x,y],[x,0,w],[y,w,0]]
  val=sum(A[i][j]**2*(z[i]-z[j])**2 for i,j in product(range(3),repeat=2))
  for cluster in set(z):
   mask=[int(a==cluster) for a in z]
   cross=sum(A[i][j]**2*(mask[i]-mask[j])**2 for i,j in product(range(3),repeat=2))
   assert val>=cross
  num+=1
print('cluster crossing',num)
# root variance lower and dominant modal variance constraint with discrete values
num=0
for n in range(2,9):
 for z in product(range(3),repeat=n):
  mean=F(sum(z),n);var=sum((a-mean)**2 for a in z)/n
  if len(set(z))>1:assert var>=F(n-1,n*n)
  for omega in set(z):
   p=F(z.count(omega),n)
   assert var>=p*F(sum((a-omega)**2 for a in z),n)
  num+=1
print('modal variance',num)
# soft cutoff algebra monotone 1-p_r <= (1-p_{r/2})p_R + 1-p_R
num=0
for a,b,c in product([F(i,10) for i in range(11)],repeat=3):
 if a<=b<=c:
  assert 1-b <= (1-a)*c+1-c
  num+=1
print('soft cutoff controls',num)
# primitive quadratic roots small p all coefficients, exact complete-square upper
num=0
for p in [3,5,7]:
 for m in [1,2]:
  P=p**m
  for a,b,c in product(range(P),repeat=3):
   if a%p==b%p==c%p==0:continue
   roots=sum((a*x*x+b*x+c)%P==0 for x in range(P))
   assert roots<=2*p**(m//2)
   num+=1
print('quadratic valuation guards',num)
# finite exact normalized signed/undressed gaps
n=41**33;T=5*41**32;s=F(n,10**80)
assert T*s < F('3.4e25')
assert F('2e-57')*(1-F('.9996877')**2)/2>F('6e-61')
assert F('1e-8')*F('4e-63')*F('6e-61')>F('1e-131')
# direct Cartan minimum independent enumeration
Z=[x for x in range(1,41) if pow(x,5,41)==1]
def c(x): return (x+20)%41-20
assert min(sum(c(a*z+b*pow(z,-1,41))**2 for z in Z) for a,b in product(range(41),repeat=2) if a or b)==74
print('finite arithmetic guards and Cartan 1680 cases PASS')
