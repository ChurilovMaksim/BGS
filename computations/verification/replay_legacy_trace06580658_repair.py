if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
# Every possible touched component p_C≥1, p_C≤B//2. p_C=1 ⇒ u=1.
count=0
for B in range(2,101):
 for p in range(1,B//2+1):
  for u in [0,1]:
   if p==1 and u==0:continue
   for j in range(min(3,B-2*p)+1):
    if B<3*j:
      assert 1-u-F(B-j,2)<=-1
      assert F(B-3*j,2)<=-F(1,2)
    else:
      if B<4: assert u==1
      ex=1-u-F(B,3)+F(B,20)+F(B,100)
      assert ex<=-F(B,50)
    count+=1
print("actual excess component bounds",count)
for B in range(4,10):
 for j in range(min(3,B-2)+1):
  if B<3*j:
   assert 1-F(B-j,2)<=0
   assert F(B-3*j,2)<0
print("untouched rare budget cases",6)
# discrete lattice hexagon area check incl boundary lower/upper, continuous area 3q²
for M in [1,2,3,5,10,20]:
 count=sum(max(abs(x),abs(y),abs(x-y))<=M for x,y in product(range(-M,M+1),repeat=2))
 assert count==3*M*M+3*M+1
print("hexagon lattice counts",6)
