if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
import itertools as it, math
from fractions import Fraction as F
from collections import Counter
import numpy as np
import sympy as s
n=0
def ck(b):
 global n
 assert b
 n+=1
def matchings(L):
 if not L:yield ();return
 a,*rest=L
 for b in rest:
  for tail in matchings([x for x in rest if x!=b]):yield ((a,b),)+tail
def cycles(m,ch):
 perm=list(range(m))
 for a,b in ch:perm[a],perm[b]=perm[b],perm[a]
 perm=[(x+1)%m for x in perm]
 seen=set(); cnt=0
 for j in range(m):
  if j not in seen:
   cnt+=1
   while j not in seen:seen.add(j);j=perm[j]
 return cnt,perm
def H(ch):
 return [[int(a<c<b)-int(a<d<b) if (a,b)!=(c,d) else 0 for c,d in ch]for a,b in ch]
def determinant(A):
 n=len(A)
 if not n:return 1
 B=[row[:] for row in A];prev=1;sgn=1
 for i in range(n-1):
  if B[i][i]==0:
   ix=next((j for j in range(i+1,n) if B[j][i]),None)
   if ix is None:return 0
   B[i],B[ix]=B[ix],B[i];sgn=-sgn
  v=B[i][i]
  for j in range(i+1,n):
   for k in range(i+1,n):B[j][k]=(v*B[j][k]-B[j][i]*B[i][k])//prev
  prev=v
 return sgn*B[-1][-1]
def rank2(A):
 rows=[sum((v%2)<<i for i,v in enumerate(row)) for row in A]; piv={}
 for v in rows:
  while v:
   k=v.bit_length()-1
   if k in piv:v^=piv[k]
   else:piv[k]=v;break
 return len(piv)
for m in [2,4,6,8,10]:
 for ch in matchings(list(range(m))):
  h=H(ch);r=rank2(h);count=0
  ck(cycles(m,ch)[0]==1+len(ch)-r)
  for mask in range(1<<len(ch)):
   sub=tuple(x for i,x in enumerate(ch) if mask>>i&1)
   v=cycles(m,sub)[0]==1
   ck(determinant(H(sub))==int(v))
   count+=v
  ck(count>=2**(r//2))
# exact Eulerian lower bound: rooted cyclic words small alphabets incl zero repeated edges
for m in range(2,8):
 groups={}
 for w in it.product(range(3),repeat=m):
  e=tuple(sorted(Counter(zip(w,w[1:]+w[:1])).items()))
  groups.setdefault((w[0],e),[]).append(w)
 for (root,e),words in groups.items():
  d=Counter(words[0]);lower=math.prod(math.factorial(v-1) for v in d.values())
  den=math.prod(math.factorial(v) for k,v in e)
  ck(len(words)*den>=lower)
# dense signed subtotal exact finite Hadamard N=4 (rational), rho=0, all lengths
M=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]],dtype=np.int64)
for m in [4,5,6,7,8]:
 for endpoints in list(it.combinations(range(m),4))[:8]:
  a,b,c,d=endpoints; ch=((a,c),(b,d));cyc,perm=cycles(m,ch);ck(cyc==1)
  total=0
  for w in it.product(range(4),repeat=m):
   if w[(a+1)%m]==w[(c+1)%m] or w[(b+1)%m]==w[(d+1)%m]:continue
   tot=1
   for j in range(m):tot*=int(M[w[(j+1)%m],w[j]])*int(M[w[perm[j]],w[j]])
   total+=tot
  if m>4:ck(total==0)
# Exact contact loop flat trace formula with complex 2x2 permutation unitary.
U=s.Matrix([[0,s.I],[1,0]])
for k in [2,3]:
 perm=[tuple(range(1,k))+(0,)]
 if k==3:perm +=[(2,0,1)]
 for sigma,pi in it.product(perm,repeat=2):
  theta=[sigma[pi.index(i)] for i in range(k)]
  cyc=[];seen=set()
  for i in range(k):
   if i not in seen:
    c=[]
    while i not in seen:seen.add(i);c.append(i);i=theta[i]
    cyc.append(c)
  for g in it.product(range(3),repeat=k):
   for gp in it.product(range(3),repeat=k):
    if sum(g)!=sum(gp):continue
    vals=[U**j for j in g];vps=[U**j for j in gp]
    left=0
    for ss in it.product(range(2),repeat=k):
     left+=s.prod(sum(vals[a][ss[sigma[a]],e]*s.conjugate(vps[a][ss[pi[a]],e])for e in range(2))for a in range(k))
    right=s.prod(s.trace(U**sum(g[a]-gp[a] for a in range(k) if pi[a] in c))for c in cyc)
    ck(s.simplify(left-right)==0)
print('exact guards:',n)
