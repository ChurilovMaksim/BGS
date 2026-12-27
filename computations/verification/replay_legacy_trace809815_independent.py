if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
# Unit kernel rank-two: four distinct coordinate slope residues
p=41
count=0
for a,b,c in product(range(1,p),repeat=3):
 d=(-a-b-c)%p
 if d and (b+2*c+3*d)%p==0: count+=1
assert count==(p-1)*(p-3)
# Native rail exact difference fibre formula, p=41^2 actual order 205
N=p*p; D=58; lam=(3+2*D)%N; T=5*p
roots=[pow(lam,j,N) for j in range(T)]
assert len(set(roots))==T and pow(lam,T,N)==1
from collections import Counter
diff=Counter(((y-x)%N,(pow(y,-1,N)-pow(x,-1,N))%N) for x,y in product(roots,repeat=2))
assert diff[0,0]==T
for (x,y),m in diff.items():
 if (x,y)!=(0,0): assert m==(p if x%p==0 else 1)
assert F(sum(m*m for m in diff.values()),T*T)==F(9,5)+8
# Formal coefficient scaling and selected negative compensation
assert F(2*3*25,16*p**4)==F(75,8*p**4)
assert 1+F('0.026678319')-F('16.47')+F('3.843')-F('2.284')+F('4.798e8')-F('5.975e16') < -F('5.97e16')
assert F('0.00087')*F(41,140)<F('0.000255')
print('rank-two kernel:',count,'; exact difference fibre',T*T,'pairs; formal and compensation guards pass')
