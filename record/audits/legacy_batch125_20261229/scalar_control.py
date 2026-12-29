"""Exact diagonal cyclic permutation trace with scalar/traceless decomposition."""
from itertools import product
import sys
checks=0
for r in range(2,7):
 for gates in product(range(4),repeat=r):
  # Single factor split {scalar=0, traceless labels=1,2}; diagonal gates illustrate
  # the exact allowed zero word and trace decomposition. No model approximation.
  vals=[[(g>>1)&1,g&1,(g&1)+1] for g in gates]
  from math import prod
  trace=sum(prod(vals[i][x[i]] for i in range(r))
            for x in product(range(3),repeat=r)
            if all(x[i]==x[(i+1)%r] for i in range(r)))
  scalar=prod(v[0] for v in vals)
  centered=sum(prod(v[k] for v in vals) for k in (1,2))
  if trace!=centered+scalar:raise ArithmeticError('cyclic split')
  checks+=1
if '--negative' in sys.argv:
 vals=[[1,0,0] for _ in range(3)]
 full=sum(prod(v[k] for v in vals) for k in range(3))
 centered=sum(prod(v[k] for v in vals) for k in (1,2))
 if full!=centered:raise ArithmeticError('omitted allowed scalar word yields unit discrepancy')
print('PASS exact scalar-cycle trace controls:',checks)
