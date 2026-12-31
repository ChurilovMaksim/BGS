import collections,math,json
from fractions import Fraction

def parts(n):
 if n==0:yield ();return
 for p in parts(n-1):
  for i in range(max(p,default=-1)+2):yield p+(i,)
checks=0
for m in range(1,10):
 d=collections.Counter()
 for p in parts(m):
  c=collections.Counter(p);h=m-len(c);b=sum(v>1 for v in c.values());d[h,b]+=1
 for (h,b),num in d.items():
  if b:
   assert Fraction(num)<=Fraction(math.comb(m,h+b)*b**(h+b),math.factorial(b));checks+=1
print(json.dumps({'partition_class_checks':checks,'max_m':9,'status':'PASS'},indent=2))
