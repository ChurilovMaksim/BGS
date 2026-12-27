if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import comb
# exact moment integral squared tent centered at 3/2
def moment(k):
 return sum(F(32)*comb(k,j)*F(3,2)**(k-j)*F(1,4)**(j+1)*(F(1,j+1)-F(2,j+2)+F(1,j+3)) for j in range(0,k+1,2))
assert moment(3)==F(363,40) and moment(4)==F(46117,3360)
def matmul(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
A=[[3,-2],[-4,3]]
B=[[1,0],[0,1]]
for _ in range(5): B=matmul(A,B)
assert B==[[3363,-2378],[-4756,3363]]
assert [[x%41 for x in row] for row in B]==[[1,0],[0,1]]
assert 2801*(2000*7*20*2801+20000)==2196824300000
assert 1-F(49,100)*F(17,8)==-F(33,800)
assert 3-F(49,100)*F(13,2)==-F(37,200)
assert 2-F(49,100)*F(9,2)==-F(41,200)
# independent all-long offset arithmetic and chronology
n=0
for a in range(1,30):
 for b in range(1,30):
  for c in range(1,30):
   m=a+b+c
   for o in range(m):
    offsets=[o%m,(o+b)%m,(o+a+b)%m]
    gaps=[(offsets[(j+1)%3]-offsets[j])%m for j in range(3)]
    assert gaps==[b,a,c]
    n+=1
print('exact moments, order-41 matrix, error exponents and',n,'cyclic offset checks')
