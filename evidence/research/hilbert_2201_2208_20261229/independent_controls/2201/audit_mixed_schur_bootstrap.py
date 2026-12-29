#!/usr/bin/env python3
"""Independent exact matrix-entry / support, tail and finite Haar-Gram tests."""
if not __debug__:raise RuntimeError('optimized Python unsupported')
from itertools import product,permutations
from fractions import Fraction as F
from math import comb
from collections import Counter
from functools import reduce
from pathlib import Path
from hashlib import sha256
f=Path(__file__).parent.parent/'geometry/design/native_small_commutator_second_moment_to_all_orders.md';assert sha256(f.read_bytes()).hexdigest()=='4e96bbebd6091e4ae8183b3221f282f8d3280ce85ceda34b07902ca3ad21ef51'
c=Counter()
def ck(b,key):
 if not b:raise ArithmeticError(key)
 c[key]+=1
def lent(p):
 seen=set();cy=0
 for j in range(len(p)):
  if j not in seen:
   cy+=1;i=j
   while i not in seen:seen.add(i);i=p[i]
 return len(p)-cy
for N,k in ((2,2),(2,3),(2,4),(3,2),(3,3)):
 A=tuple(product(range(N),repeat=k))
 for pi in permutations(range(k)):
  for neg in product((0,1),repeat=k):
   ins=[(i,pi[i]) for i in range(k) if not neg[i] and neg[pi[i]]];outs=[(i,pi[i]) for i in range(k) if neg[i] and not neg[pi[i]]];l=len(ins);ck(l==len(outs) and l<=lent(pi),'opposite-contractions-vs-transposition-length')
   through=set(range(k))-set(sum((list(z) for z in ins),[])); cols=[]
   for y in A:
    col=set()
    for qi,x in enumerate(A):
     # Swap incoming/outgoing raw indices on every transposed leg of the original permutation.
     x0=tuple(y[i] if neg[i] else x[i] for i in range(k));y0=tuple(x[i] if neg[i] else y[i] for i in range(k))
     if all(x0[pi[i]]==y0[i] for i in range(k)):col.add(qi)
    cols.append(col)
   for a,y in enumerate(A):
    for b,z in enumerate(A):
     v=len(cols[a]&cols[b]);rhs=N**l * int(all(y[i]==y[j] and z[i]==z[j] for i,j in ins) and all(y[i]==z[i] for i in through))
     ck(v==rhs,'exact-partial-transposed-Gram-and-input-support')
   if l>0:ck(max(map(len,cols))==N**l,'noncontractive-unscaled-partial-transpose-control')
# Independent fixed-dimensional rational Gram inverse and trace contraction.
for k,N in ((2,3),(3,5),(4,9)):
 P=list(permutations(range(k)));perms=len(P);A=[[F(N)**(-lent(tuple(a.index(b[i]) for i in range(k)))) for b in P] for a in P]
 Id=[[int(i==j) for j in range(perms)] for i in range(perms)];inv=[row[:]+list(map(F,z)) for row,z in zip(A,Id)]
 for j in range(perms):
  p=next(i for i in range(j,perms) if inv[i][j]);inv[j],inv[p]=inv[p],inv[j];a=inv[j][j];inv[j]=[x/a for x in inv[j]]
  for i in range(perms):
   if i!=j and inv[i][j]:a=inv[i][j];inv[i]=[x-a*y for x,y in zip(inv[i],inv[j])]
 for i in range(perms):
  for j in range(perms):
   ck(sum(A[i][s]*inv[s][perms+j] for s in range(perms))==Id[i][j],'fixed-k-Haar-Gram-inverse')
# Exact induction residual, including r vastly beyond what exact angular unwrapping permits.
tau=F(1,10**80);delta=40000*tau
for r in range(3,27):
 for n in range(r,2*r+1):
  tail=sum(comb(n,j)*delta**j for j in range(r,n+1));ck(tail<=(4*delta)**r<F(1,100000)*tau*tau,'high-order-commutator-tail-margin')
ck((4*delta)**3<F(1,100000)*tau*tau and 4*delta<1,'decreasing-exponential-tail-all-degrees')
print(dict(c))
