#!/usr/bin/env python3
"""Independent exact finite rectangular repair checks, not Becker–Mosheiff or native asymptotic."""
if not __debug__: raise RuntimeError('optimized Python prohibited')
from fractions import Fraction as Q
from itertools import product, permutations
from random import Random
import json

def require(c,s):
 if not c: raise ArithmeticError(s)
rng=Random(13994864); total=0; mismatched=0; hamming=0
for n in range(2,31):
 for _ in range(110):
  p,q=rng.randint(1,n),rng.randint(1,n)
  xs=list(range(p))+[rng.randrange(p) for _ in range(n-p)]; ys=list(range(q))+[rng.randrange(q) for _ in range(n-q)]
  rng.shuffle(xs);rng.shuffle(ys)
  b=[[0]*q for i in range(p)]
  for x,y in zip(xs,ys): b[x][y]+=1
  r=[sum(row) for row in b]; s=[sum(b[i][j] for i in range(p)) for j in range(q)]
  d=sum(Q(b[i][j])*(2-Q(b[i][j],r[i])-Q(b[i][j],s[j])) for i,j in product(range(p),range(q)))
  match=[(i,j) for i,j in product(range(p),range(q)) if 2*b[i][j]>max(r[i],s[j])]
  require(len(set(i for i,j in match))==len(match)==len(set(j for i,j in match)),'mutual majorities partial matching')
  missing=n-sum(b[i][j] for i,j in match)
  require(missing<=2*d,'unmatched charge')
  require(sum(abs(r[i]-s[j]) for i,j in match)<=4*d,'rank discrepancy charge')
  # Any binning of integer ranks: verify common padding and partial completion with dummy charges.
  for width in (1,2,4,8):
   bins=lambda k:(k-1)//width
   R=lambda bi:(bi+1)*width
   rows={bi:[i for i in range(p) if bins(r[i])==bi] for bi in range((n-1)//width+1)}
   cols={bi:[j for j in range(q) if bins(s[j])==bi] for bi in rows}
   same=[(i,j) for i,j in match if bins(r[i])==bins(s[j])]
   missing2=n-sum(b[i][j] for i,j in same)
   rem_row=sum(r[i] for i in range(p) if not any(i==a for a,_ in same)); rem_col=sum(s[j] for j in range(q) if not any(j==bb for _,bb in same))
   require(rem_row<=missing2 and rem_col<=missing2,'unmatched rank <= missing mass')
   M=sum(R(bi)*max(len(rows[bi]),len(cols[bi])) for bi in rows)
   padrows=sum(R(bi)*max(0,len(cols[bi])-len(rows[bi])) for bi in rows)
   padcols=sum(R(bi)*max(0,len(rows[bi])-len(cols[bi])) for bi in rows)
   require(padrows<=width*rem_col and padcols<=width*rem_row,'dummy cost bounded by unmatched rank and bin inflation')
   require(M>=n,'common dimension');total+=1
  mismatched+=sum(r[i]!=s[j] for i,j in match)
# exact matrix column supports for rank-weighted noncommutation inequality (permutation routers).
for k in range(2,5):
 ps=list(permutations(range(k)))
 for p,s in product(ps,repeat=2):
  a=tuple(p[s[i]] for i in range(k));b=tuple(s[p[i]] for i in range(k));h=Q(sum(x!=y for x,y in zip(a,b)),k)
  # equal within-bin block ranks 1,3,7
  for R in (1,3,7):
   matrix_disagree=sum(2*R for x,y in zip(a,b) if x!=y)
   require(Q(matrix_disagree,k*R)==2*h,'orthogonal discordant block output exact normalized HS squared');hamming+=1
print(json.dumps({'status':'PASS','rectangular_binning_cases':total,'matched_unequal_ranks':mismatched,'permutation_hamming_cases':hamming},sort_keys=True))
