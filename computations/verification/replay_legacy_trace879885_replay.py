if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from itertools import product
from fractions import Fraction as F
# Exact independent cluster independent-set bound.
n=0
for m in range(3,13):
 for mask in range(1,1<<m):
  if mask==(1<<m)-1:
   chosen=[]
   for t in range(1,m):
    if all(min((t-u)%m,(u-t)%m)>=3 for u in chosen):chosen.append(t)
   assert 5*len(chosen)>=m-1
  else:
   a=next(t for t in range(m) if not mask>>t&1)
   seq=[(a+j)%m for j in range(1,m)]
   run=[]
   for t in seq+[-1]:
    if t>=0 and mask>>t&1:run.append(t)
    else:
     ch=run[::3];assert 3*len(ch)>=len(run)
     assert all((x-y)%m>=3 for i,x in enumerate(ch) for y in ch[:i]);run=[]
  n+=1
print('879 marked cluster independent sets',n)
def H(m):
 return [[-6 if i==j else int((i-j)%m in (1,m-1)) for j in range(m)] for i in range(m)]
def det(B):
 a=[[F(z) for z in row] for row in B];p=F(1);n=len(a)
 for k in range(n):
  v=a[k][k];assert v
  p*=v
  for i in range(k+1,n):
   r=a[i][k]/v
   for j in range(k+1,n):a[i][j]-=r*a[k][j]
 return p
t0,t1=2,6;n=0
for m in range(2,31):
 t0,t1=t1,6*t1-t0
 if m>=3:
  assert abs(det(H(m)))==t1-2;n+=1
print('882 exact independent determinant elimination',n)
# Exact quadratic action under arbitrary deck translations.
def S(x,y):return (-3*x*x+2*x*y-3*y*y)/8
def act(q,r):return sum(S(q[i+1] if i+1<len(q) else q[0]+r,q[i]) for i in range(len(q)))
n=0
for m in range(3,8):
 for r in range(4):
  for u in product((-1,0,1),repeat=m):
   q=[F(i*i-5,13) for i in range(m)]
   k=[i%3-1 for i in range(m)]
   A=H(m)
   du=[sum(a*b for a,b in zip(row,u)) for row in A]
   q2=[a+4*b for a,b in zip(q,u)]
   k2=[a+b for a,b in zip(k,du)]
   L=4*F(-3*r,4)*u[0]+4*F(r,4)*u[-1]-4*sum(a*b for a,b in zip(k,u))-2*sum(a*b for a,b in zip(u,du))
   assert act(q2,r)-sum(a*b for a,b in zip(k2,q2))-(act(q,r)-sum(a*b for a,b in zip(k,q)))==L
   assert L.denominator==1;n+=1
print('884 exact deck-action invariance',n)
# Exact lower exponent via log series: log2 >2/3+2/(3^3*3)+2/(3^5*5); log(1-x)>=-x/(1-x).
l2=2*sum(F(1,3)**(2*j+1)/(2*j+1) for j in range(3));x=F(2,10000)
assert l2/4-2*x/(1-x)>F(17,100)
print('885 exact lower exponential margin > .17')
