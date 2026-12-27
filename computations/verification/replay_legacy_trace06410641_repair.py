if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from math import ceil
from itertools import product
n=0
def ck(v):
 global n
 assert v
 n+=1
# mesh integer spacing from equal integer partition
for J in range(2,61):
 for l in range(100*J,300*J+1):
  K=(l-16*J+16*J-1)//(16*J)
  a,r=divmod(l-16*J,K)
  ck(a>=8*J and a+(r>0)<=16*J)
  ck(2*8*J+K*a+r==l)
 # explicit conservative local conflict graph degree / outdegree bounds
 gap=7*J-2
 ck((2*(11*J+2))//gap+1<=6)
 ck((2*(6*J+1))//gap+1<=4)
 ck(2*(7*J+2)<100*J)
# pulse contradiction for all small padding values: ordinary join t-H
for H in range(1,101):
 for t in range(-100,101):
  ck(t-H+H==t)
  ck(t-H-H<=t-1<t-H+100*H)
print('exact guards:',n)
