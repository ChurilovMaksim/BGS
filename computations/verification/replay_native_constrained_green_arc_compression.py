"""Exact rational Green compression on reciprocal arc cocycles; no nonlinear trace claim."""
from fractions import Fraction as Q
from itertools import permutations
from random import Random

def insist(ok,msg):
 if not ok: raise RuntimeError(msg)
def identity(n):return [[Q(i==j) for j in range(n)] for i in range(n)]
def transpose(a):return list(map(list,zip(*a)))
def sub(a,b):return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def mul(a,b):return [[sum(x*y for x,y in zip(r,s)) for s in transpose(b)] for r in a]
def diag(d):return [[d[i] if i==j else Q(0) for j in range(len(d))] for i in range(len(d))]
def perm(p):return [[Q(j==p[i]) for j in range(len(p))] for i in range(len(p))]
def inv(a):
 n=len(a)
 v=[list(row)+i for row,i in zip(a,identity(n))]
 for i in range(n):
  j=next(j for j in range(i,n) if v[j][i])
  v[i],v[j]=v[j],v[i]
  d=v[i][i];v[i]=[x/d for x in v[i]]
  for j in range(n):
   if j!=i:
    c=v[j][i];v[j]=[x-c*y for x,y in zip(v[j],v[i])]
 return [r[n:] for r in v]
def determinant2(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def rank(a):
 v=[list(row) for row in a];start=0
 for i in range(len(v[0])):
  j=next((k for k in range(start,len(v)) if v[k][i]),None)
  if j is None:continue
  v[start],v[j]=v[j],v[start]
  d=v[start][i]
  for k in range(start+1,len(v)):
   c=v[k][i]/d
   v[k]=[x-c*y for x,y in zip(v[k],v[start])]
  start+=1
 return start
def unit_product_cycles(R):
 L=len(R); touched=set();units=0
 for j in range(L):
  if j in touched:continue
  weight=Q(1)
  while j not in touched:
   touched.add(j)
   nex=next(i for i,c in enumerate(R[j]) if c)
   weight*=R[j][nex]
   j=nex
  units+=weight==1
 return units
def cycle(seq):
 p=[None]*len(seq)
 for a,b in zip(seq,seq[1:]+seq[:1]):p[a]=b
 return p
def contracted(order,mu,L):
 out=[[Q(0) for _ in L] for _ in L]
 for k,i in enumerate(L):
  j=order[i];w=Q(1)
  while j not in L:
   w*=mu[j];j=order[j]
  out[k][L.index(j)]=w
 return out
def replay(c,t,mu,L):
 n=len(c);I=identity(n);I_L=identity(len(L));B=mul(diag(mu),perm(c))
 sigma=[None]*n
 for i,j in enumerate(c):sigma[j]=t[i]
 P=perm(sigma);A=mul(P,B);D=sub(P,I)
 G=sub(mul(inv(sub(I,A)),P),inv(sub(I,B)))
 C=mul(sub(I,B),inv(sub(I,A)))
 reconstructed=mul(mul(sub(I,B),G),sub(I,B))
 insist(reconstructed==mul(C,D),'full corrected Green identity')
 exact=[[G[c[i]][j] for j in L] for i in L]
 S_B=contracted(c,mu,L); S_T=contracted(t,mu,L);W=diag([mu[i] for i in L])
 direct=sub(mul(S_T,inv(sub(I_L,mul(W,S_T)))),mul(S_B,inv(sub(I_L,mul(W,S_B)))))
 factor=mul(mul(inv(sub(I_L,mul(S_T,W))),sub(S_T,S_B)),inv(sub(I_L,mul(W,S_B))))
 insist(exact==direct==factor,('restricted Green identity',c,t,L))
 a=mul(W,S_T);b=mul(W,S_B)
 paired=mul(mul(mul(sub(I_L,b),inv(S_B)),exact),sub(I_L,b))
 paired_factor=mul(mul(mul(sub(I_L,b),inv(b)),inv(sub(I_L,a))),sub(a,b))
 insist(paired==paired_factor,('paired physical-coordinate factor',c,t,L))
 R=mul(a,inv(b));Rdiff=sub(R,I_L)
 insist(rank(paired)==len(L)-unit_product_cycles(R),('weighted permutation rank',c,t,L))
 return exact,S_B,S_T,paired,Rdiff

def main():
 R=Random(397052)
 cases=0
 for n in range(2,7):
  c=cycle(list(range(n)))
  for order in permutations(range(1,n)):
   t=cycle([0,*order])
   mu=[Q(1,2**R.randrange(1,7)) for _ in range(n)]
   L=sorted(R.sample(range(n),R.randrange(1,n+1)))
   replay(c,t,mu,L);cases+=1
 c=cycle([0,2,1,3]);t=cycle([0,3,1,2]);mu=[Q(1,8),Q(1,16),Q(1,2),Q(1,4)];L=[0,1]
 F,S_B,S_T,paired,Rdiff=replay(c,t,mu,L)
 insist(determinant2(sub(S_T,S_B))==Q(1,16),'weighted rank witness')
 insist(determinant2(F)==Q(65536,1046529),'full Green factor in rank witness')
 insist(determinant2(paired)==determinant2(Rdiff)==Q(-1,2),'paired-coordinate determinant')
 mu[3]=mu[2]
 F,S_B,S_T,paired,Rdiff=replay(c,t,mu,L)
 insist(not any(map(any,F)) and S_B==S_T,'equal-length null bubble')
 print('exact reciprocal-cycle cases',cases)
 print('same-long-order rank-2 defect-coordinate det 65536/1046529; paired det -1/2; equal short travels exact null')
if __name__=='__main__':main()
