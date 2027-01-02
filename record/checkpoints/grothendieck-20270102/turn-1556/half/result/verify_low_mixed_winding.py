import json, math
from fractions import Fraction as Q
# Exact 2x2 integer arithmetic for balanced quotient, plus norm-product count at finite scales.
def mul(A,B):return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def power(A,d):
 B=[[1,0],[0,1]]
 for _ in range(d):B=mul(B,A)
 return B
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
S=[[3,4],[2,3]]; Sinv=[[3,-4],[-2,3]]
count=0
for d in range(1,11):
 A=power(S,d); A[0][0]-=1;A[1][1]-=1
 B=mul(A,power(Sinv,d//2))
 if det(A)!=det(B):raise RuntimeError('same index')
 C=mul(B,power(S,d//2))
 if C!=A:raise RuntimeError('inverse balance')
 for q,p in ((1,0),(0,1),(-1,1),(3,-5),(8,13)):
  if q*q-2*p*p==0:raise RuntimeError('irrational shape')
  count+=1
rt=math.sqrt(2); checks=0; ratio=0
# Grid radius at most 80; test exact norm lower and strip count across high aspect.
pts=[(q+rt*p,q-rt*p,q,p) for q in range(-80,81) for p in range(-80,81)]
for A in (.02,.04,.08,.2,.5,1,2,4,8,16,32,64,128):
 for B in (.02,.04,.08,.2,.5,1,2,4,8,16,32,64,128):
  xs=[(u,s) for u,s,q,p in pts if abs(u)<=A and abs(s)<=B]
  if len(xs)>4*A*B+2:raise RuntimeError((A,B,len(xs)))
  ratio=max(ratio,len(xs)/(A*B+1));checks+=1
print(json.dumps({'status':'PASS finite balanced lattice and rectangular counts only','balance':count,'rectangles':checks,'max_count_per_ABplus1':ratio},sort_keys=True))
