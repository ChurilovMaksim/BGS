"""Finite exact circle combinatorics and nonnative metaplectic comparator only."""
from fractions import Fraction as F

def require(c):
 if not c:raise AssertionError('two-mark cutoff identity')
def rank(m,L,s):
 parents=list(range(m))
 def find(x):
  while x!=parents[x]:parents[x]=parents[parents[x]];x=parents[x]
  return x
 k=0
 for i in range(L):
  a,b=find(i),find((i+s)%m)
  if a!=b:parents[a]=b;k+=1
 return k
n=0
for m in range(3,49):
 for L in range(1,m):
  for s in range(1,m):require(2*rank(m,L,s)>=L);n+=1
print('PASS: circular repeat graph ranks',n)
n=0;total=0
for m in range(3,37):
 for L in range(1,m):
  if 3*L<=m:continue
  matches=set()
  M=m-2*L
  if M>0:
   for i in range(m):
    for j in range(m):
     for upper in (True,False):
      ii=(i+L+int(upper)*M)%m;jj=(j+L+int(not upper)*M)%m
      require(ii!=i and jj!=j)
      matches.add(tuple(sorted(((i,j),(ii,jj)))))
  require(len(matches)==(m*m if M>0 else 0));n+=1;total+=len(matches)
print('PASS: exact unordered bare placements',n,total)
# The raw classical map S=[[3,4],[2,3]], det 1. S^5-I=41[[82,116],[58,82]].
def mm(A,B,N):return tuple(sum(A[2*i+k]*B[2*k+j] for k in range(2))%N for i in range(2) for j in range(2))
S=(3,4,2,3);I=(1,0,0,1)
def vp(a):
 t=0
 while a and a%41==0:a//=41;t+=1
 return t
n=0
for power in (1,2,3):
 N=41**power;step=mm(S,S,N);A=I;energy=F(0)
 for j in range(1,2*N+1):
  A=mm(A,step,N);B=tuple((a-b)%N for a,b in zip(A,I))
  r=min(power,1+vp(j)) if j%5==0 else 0
  if r==power:require(B==(0,0,0,0))
  else:
   g=41**r;require(all(a%g==0 for a in B));C=tuple(a//g for a in B);require((C[0]*C[3]-C[1]*C[2])%41!=0)
  energy+=F(41**(2*r),N*N);n+=1
 T=5*N//41
 m=round(F(3*N,2));alpha=F(113,246)
 def effective(x):return x-2*(-(-alpha*x).__floor__())
 found=next(x for x in range(m-500,m+501) if effective(x)==T)
 require(abs(F(found,N)-F(3,2))<=F(100,N))
 print('PASS: modular comparator level',power,'crossing m',found,'positive energy',float(energy))
print('PASS: exact modular clock count',n)
