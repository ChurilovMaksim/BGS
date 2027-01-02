from fractions import Fraction as Q
from itertools import product
from math import prod
import json
counts=dict(telescope=0,reroot=0,diag=0,distinct=0,firstcell=0)
for d in range(1,5):
 for z in product((Q(0),Q(1,3),Q(1)),repeat=d):
  for ell in range(1,8):
   A=[];L=[]
   for r in range(d):
    a=1-prod(1-z[(r+t)%d] for t in range(ell))
    t=sum(z[(r+j)%d]*prod(1-z[(r+t)%d] for t in range(j)) for j in range(ell))
    l=z[r]*sum(prod(1-z[(r-t)%d] for t in range(1,j+1)) for j in range(ell))
    if a!=t or not 0<=l<=ell:raise ValueError('telescope')
    A.append(a);L.append(l);counts['telescope']+=1
   if sum(A)!=sum(L):raise ValueError('reroot')
   counts['reroot']+=1
   if sum(x*y for x in A for y in A)!=sum(x*y for x in L for y in L):raise ValueError('diag')
   counts['diag']+=1
   # independent distinct geometric orbit names, one with period d, other with period1
   b=Q(-3,7);c=Q(5,11);a2=1-Q(2,3)**ell;l2=Q(1,3)*sum(Q(2,3)**j for j in range(ell))
   if b*c*sum(A)*a2!=b*c*sum(L)*l2:raise ValueError('distinct')
   counts['distinct']+=1
# Exact first-cell prior-no-mutual telescope independent of first-hit details
for M in range(1,5):
 for x in product((Q(0),Q(1,3),Q(1)),repeat=M):
  for y in product((Q(0),Q(2,3),Q(1)),repeat=M):
   f=[u*v for u,v in zip(x,y)]
   if 1-prod(1-u for u in f)!=sum(u*prod(1-v for v in f[:j]) for j,u in enumerate(f)):raise ValueError('firstcell')
   counts['firstcell']+=1
print(json.dumps(counts,sort_keys=True))
