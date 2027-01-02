#!/usr/bin/env python3
"""Independent exact matrix/coarse phase and hard-arc bounds for 980a2ef3. No native fixed-tau asymptotic inferred from finite."""
import numpy as np
import math,json,random
from collections import defaultdict
ct=defaultdict(int)
def ck(v,k):
 if not v:raise RuntimeError(k)
 ct[k]+=1
# Exact restricted image d(Z/N)^2, including enormous signed powers and all p-adic depths.
L=((3,-2),(-4,3));I=((1,0),(0,1));p=41
def MM(A,B,N):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2))%N for j in range(2)) for i in range(2))
def inv(A,N):
 a,b=A[0];c,d=A[1];t=pow((a*d-b*c)%N,-1,N);return ((d*t%N,-b*t%N),(-c*t%N,a*t%N))
def power(A,j,N):
 if j<0:A,j=inv(A,N),-j
 B=I
 while j:
  if j%2:B=MM(B,A,N)
  A=MM(A,A,N);j//=2
 return B
def add(A,B,N):return tuple(tuple((a+b)%N for a,b in zip(x,y)) for x,y in zip(A,B))
def sub(A,B,N):return tuple(tuple((a-b)%N for a,b in zip(x,y)) for x,y in zip(A,B))
def v41(x):
 x=abs(x);r=0
 while x and x%41==0:x//=41;r+=1
 return r
for n in (1,2,3,5,11,45):
 N=p**n
 for h in (1,2,5,41,205,N//4,N):
  A=power(L,h,N);Cp=add(A,I,N);invCp=inv(Cp,N);ck(MM(Cp,invCp,N)==I,'antigrid_plus_unit')
  for j in (1,-1,2,-5,41,-205,41**(n+1),5*41**n):
   Lj=MM(sub(power(A,2*j,N),I,N),invCp,N)
   d=1 if (j*h)%5 else p**min(n,1+v41(j*h)); Q=N//d
   ck(all(x%d==0 for row in Lj for x in row),'exact_image_divisibility')
   if Q>1:
    a,b=Lj[0];c,e=Lj[1];ck(((a//d)*(e//d)-(b//d)*(c//d))%41!=0,'exact_image_surjective_reduced')
   else:ck(Lj==((0,0),(0,0)),'exact_scalar_collapse')
# Coarse Parseval directly on complex signed Fourier arrays (actual exact finite alias groups).
rng=np.random.default_rng(4137);worst=-1;wrong=0
for N in (5,9,15,21,41):
 u=np.arange(N);labels=np.array([(a,b) for a in range(N) for b in range(N)]);case=[q for q in range(1,N+1) if N%q==0]
 for rep in range(15):
  k=rng.normal(size=N*N)+1j*rng.normal(size=N*N);k/=np.linalg.norm(k);k=k.reshape(N,N)
  for S in (I,((3,-4),(-2,3)),((1,2),(0,1))):
   u2=(S[0][0]*labels[:,0]+S[0][1]*labels[:,1])%N;v2=(S[1][0]*labels[:,0]+S[1][1]*labels[:,1])%N
   aa=k.ravel()*k[u2,v2].conj()
   for Q in case:
    C=np.zeros((Q,Q),complex);np.add.at(C,(labels[:,0]%Q,labels[:,1]%Q),aa)
    P=np.zeros((Q,Q));np.add.at(P,(labels[:,0]%Q,labels[:,1]%Q),abs(k.ravel())**2)
    val=np.mean(abs(np.fft.fft2(C))**2);bound=sum(P[a,b]*P[(S[0][0]*a+S[0][1]*b)%Q,(S[1][0]*a+S[1][1]*b)%Q] for a in range(Q) for b in range(Q))
    worst=max(worst,val-bound);ck(val<=bound+1e-12 and bound<=P.max()+1e-12,'coarse_character_parseval_bins')
    if Q<N and val>np.sum(abs(aa)**2)+1e-4:wrong+=1
ck(wrong>100,'wrong_full_mesh_counterexample')
# Hard circular atom bin bracketing: actual positions and heavy atoms exact, all intervals endpoints after reading spectrum.
for n in (7,15,50,100):
 for rep in range(30):
  mass=rng.dirichlet(rng.uniform(.05,2,n))
  for delta in (.025,.07,.15):
   bins=[];current=[];total=0.
   for i,x in enumerate(mass):
    if x>delta:
     if current:bins.append(current);current=[];total=0
     bins.append([i]);continue
    current.append(i);total+=x
    if total>=delta:bins.append(current);current=[];total=0
   if current:bins.append(current)
   for a in range(n):
    for count in (1,n//3,n-1,n):
     arc={(a+i)%n for i in range(count)};lo=set(j for b in bins if set(b)<=arc for j in b);hi=set(j for b in bins if set(b)&arc for j in b)
     ck(lo<=arc<=hi and sum(mass[j] for j in hi-lo)<=4*delta+1e-12,'adaptive_atom_brackets')
     ck(all(not(mass[i]>delta and i in hi-lo) for i in range(n)),'heavy_atom_exact')
print(json.dumps({'status':'PASS','checks':dict(ct),'total':sum(ct.values()),'maximum_coarse_residual':worst,'wrong_mesh_witnesses':wrong,'scope':'exact actual cat restricted lattice, synthetic complex Fourier alias and adaptive hard atom bounds; no asymptotic numeric inference'},sort_keys=True,indent=2))
