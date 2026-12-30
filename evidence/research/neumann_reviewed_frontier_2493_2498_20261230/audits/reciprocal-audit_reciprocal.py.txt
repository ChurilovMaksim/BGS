from collections import Counter,defaultdict
from fractions import Fraction as F
import math
modes=tri=eq=0
for N in range(1,11):
 S=tuple(range(N)); got=defaultdict(list)
 for m in range(1,3*N+11):
  D=Counter()
  for i in range(N):
   a=list(S);a[i]+=m
   if len(set(a))!=N:continue
   for j in range(N):
    b=a[:];b[j]-=m
    if len(set(b))!=N:continue
    D[tuple(sorted(b))]+=(-1)**sum(x>y for k,x in enumerate(b) for y in b[k+1:])
  assert D.pop(S)==min(m,N)
  for b,v in D.items():
   holes=sorted(set(S)-set(b));out=sorted(set(b)-set(S));assert len(holes)==len(out)==2
   n=out[1]-holes[1];M=out[1]-holes[0]
   assert m in (n,M) and sum(x*x for x in b)-sum(x*x for x in S)==2*n*M and abs(v)==1
   got[b].append((m,v,n,M));modes+=1
 for b,L in got.items():
  m,sign,n,M=L[0]
  if M<=3*N+10:assert sorted((j,s) for j,s,_,_ in L)==[(n,sign if m==n else -sign),(M,-sign if m==n else sign)] and len(L)==2
  for t0 in [F(0),F(2,7)]:
   A=F(11,3); assert -A*M/N-(t0+A/M)*n*M/N==-A*n/N-(t0+A/n)*n*M/N;eq+=1
 if N>=3:
  edges={(n,M) for L in got.values() for _,_,n,M in L}
  for n in range(N,2*N+1):assert {(n,n+1),(n,n+2),(n+1,n+2)}<=edges;tri+=1
  for n in range(2,N):assert {(n,n+N-2),(n,n+N-1),(n+N-2,n+N-1)}<=edges;tri+=1
  assert [b for a,b in edges if a==1]==[N]
print("PASS",modes,"character moves",tri,"rigidity triangles",eq,"rational exponent controls")
