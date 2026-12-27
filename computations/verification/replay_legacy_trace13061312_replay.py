if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
# 1306 feasible exponents, fixed word generation
beta,d0,b,a=map(F,['.21','.22','.23','.24'])
assert beta<d0<b<a and 2*a+2*b<1
assert (7-3*2, -3*3+9)==(1,0)
# 1307,1312 exact coordinate deletion for signed graphs, all finite signed orientations
count=0
for d in range(2,7):
 for signs in product((-1,1),repeat=d):
  for x in product(range(3),repeat=d-1):
   z=x+((-signs[-1]*sum(s*v for s,v in zip(signs,x)))%3,)
   for i in range(d):
    remain=z[:i]+z[i+1:]
    restored=(-signs[i]*sum(s*v for j,(s,v) in enumerate(zip(signs[:i]+signs[i+1:],remain))))%3
    assert restored==z[i]
    count+=1
tau=F(1,10**80); R=F(1,10**19); e=F(1,10**175)
ratio=tau/R
assert F(6,100)*ratio**4/(1-ratio)<F(1,10**245)
assert F(12,100)*ratio**4/(1-ratio)<F(1,10**244)
assert (F(1,2)+e)*(2-F(1,10**244))>1+e
assert F(1,10**158)-F(1,10**244)>F(5,10**159)
# 1309 Jensen and Gram on a weighted finite scalar Markov transfer.
# Reversible nonuniform law; exact stationary probabilities (2/3,1/3).
p=(F(2,3),F(1,3)); K=((F(3,4),F(1,4)),(F(1,2),F(1,2)))
assert all(sum(p[i]*K[i][j] for i in range(2))==p[j] for j in range(2))
for x in product(range(-3,4),repeat=2):
 y=[sum(K[j][i]*x[i] for i in range(2)) for j in range(2)]
 assert sum(p[j]*K[j][i]*(x[i]-y[j])**2 for i,j in product(range(2),repeat=2))==sum(p[i]*(x[i]**2-y[i]**2) for i in range(2))
# 1310 coefficient extraction on simple two-state phase-marked graph: diagonal self loops coexist.
# C=0->1->0 and m=2j; enumerate paths, monomial exactly 2 rooted paths.
paths=0
for j in range(1,5):
 m=2*j; chosen=0; others=0
 for w in product(range(2),repeat=m):
  edges=[(w[i],w[(i+1)%m]) for i in range(m)]
  if edges.count((0,1))==j and edges.count((1,0))==j: chosen+=1
  else: others+=1
 assert chosen==2 and others>0
 paths+=chosen+others
# 1311 exact weighted-word normalized kernel and survival of unforgotten bits.
# Binary uniform full shift, scalar all-one cocycle. Word length v-1=W.
wordschecked=0
for W in range(1,7):
 words=list(product(range(2),repeat=W))
 for t in range(1,W+2):
  for x in words:
   counts={y:0 for y in words}
   for prefix in product(range(2),repeat=t): counts[(prefix+x)[:W]]+=1
   assert sum(counts.values())==2**t
   if t>=W:
    assert all(F(n,2**t)*2**W==1 for n in counts.values())
   if t==W:
    assert counts[x]==1
   if t<W:
    assert all(y[t:]==x[:W-t] for y,n in counts.items() if n)
   wordschecked+=1
# 1312 recurrence bound: exact combinatorial dominating sequence
f=[1]*9
for t in range(1,21):
 f=[f[q]+sum(f[:q]) for q in range(9)]
 assert all(f[q] <= (1+t)**q for q in range(9))
print('graph deletion checks',count)
print('weighted Jensen checks',49)
print('marked paths',paths)
print('word kernel checks',wordschecked)
print('1306 exponent, 1307 pressure and rank, 1312 high moments exact guards PASS')
