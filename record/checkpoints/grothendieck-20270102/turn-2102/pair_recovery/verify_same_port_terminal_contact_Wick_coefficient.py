import numpy as np
from itertools import permutations
rng=np.random.default_rng(4130)
perms=list(permutations(range(4)))
der=[p for p in perms if all(p[i]!=i for i in range(4))]
def cyc4(p):
 j=0;seen=set()
 while j not in seen:seen.add(j);j=p[j]
 return len(seen)==4
connected=[p for p in der if cyc4(p)]
lead=(1,0,3,2);cross=[p for p in der if p!=lead and p not in connected]
assert len(perms)==24 and len(connected)==6 and len(cross)==2
records=[]
for N in [9,17,33,65,101]:
 U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 V=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 # Rows B_(i,j)=E_ij: exact separated leaf family with orthogonal one-dimensional vectors.
 U=U.conj().T;V=V.conj().T;UV=U.conj().T@V
 i,j=np.indices((N,N));i=i.ravel();j=j.ravel()
 R=int(np.sqrt(N));tot=0j;conn=0.;crosssum=0.;pairnum=0
 # a_x=e_j, b_x=U e_i, a_y=e_l, b_y=V e_k.
 for di in range(-R,R+1):
  for dj in range(-R,R+1):
   k=(i+di)%N;l=(j+dj)%N
   G=np.zeros((4,4,len(i)),complex)
   for a in range(4):G[a,a]=1
   G[0,1]=U[j,i];G[0,2]=(j==l);G[0,3]=V[j,k]
   G[1,2]=U[l,i].conj();G[1,3]=UV[i,k];G[2,3]=V[l,k]
   for a in range(4):
    for b in range(a+1,4):G[b,a]=G[a,b].conj()
   bidx=[1,0,3,2]
   for p in perms:
    val=np.prod([G[bidx[a],p[a]] for a in range(4)],axis=0).sum()
    tot+=val
    if p in connected:conn+=abs(val)
    if p in cross:crosssum+=abs(val)
   pairnum+=N*N
 expected=tot.real/N**4/np.prod(1+np.arange(4)/N)
 leading=pairnum/N**4
 records.append(dict(N=N,scaled_leading=N*leading,scaled_exact=N*expected,scaled_error=N*abs(expected-leading),scaled_connected=N*conn/N**4,scaled_pair_cross=N*crosssum/N**4))
 assert abs(tot.imag)<1e-8*pairnum
 assert crosssum<=2*N*N+1e-5
 # crude connected 6*N²*O(sqrtN) bound, row matrix-unit test
 assert conn<=60*N*N*np.sqrt(N)
for r in records: print(r)
