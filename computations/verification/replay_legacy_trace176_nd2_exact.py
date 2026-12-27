if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from sympy import Matrix,isprime,primitive_root
from math import gcd,lcm
from itertools import product
import numpy as np
CK={1:(40,-4),2:(0,-2),5:(0,-1),6:(-20,-2),7:(360,0),8:(-20,2),9:(0,1)} # 800*c
for m in (2,3,5,7):
 C=Matrix(m,m,lambda i,j:int((j-i)%m==1)); H=6*Matrix.eye(m)-C-C.T
 D=int(H.det());d=D//gcd(D,*map(int,H.adjugate()));Ad=H.adjugate()*d/D
 if m%2:
  h=d//4
  pts=np.stack(np.meshgrid(np.arange(h,dtype='int64'),np.arange(h,dtype='int64'),indexing='ij'),axis=-1).reshape(-1,2)
  seq=[pts[:,0],pts[:,1]]
  for _ in range(m-2):seq.append((6*seq[-1]-seq[-2])%h)
  W=(d//2+4*np.stack(seq,axis=1))%d
 else:
  pts=set(tuple((a*int(Ad[j,0])+b*int(Ad[j,1]))%d for j in range(m)) for a,b in product(range(d),repeat=2))
  rad=[]
  for y in product(range(4),repeat=m):
   hh=H*Matrix(y)
   if all(x%4==0 for x in hh):rad.append((y,[int(x//4) for x in hh]))
  W=np.array([w for w in pts if all((d*sum(a*b for a,b in zip(y,hh))-2*sum(a*b for a,b in zip(w,hh)))%(2*d)==0 for y,hh in rad)],dtype='int64')
 codes=(W[:,0]*d+W[:,1]);can=codes.copy()
 for j in range(m):
  for V in (np.roll(W,j,axis=1),np.roll(W[:,::-1],j,axis=1)):
   can=np.minimum(can,V[:,0]*d+V[:,1])
 _,idx=np.unique(can,return_index=True); reps=W[idx]
 order=lcm(d,4);q=(10**16//order)*order+1
 while not isprime(q):q+=order
 z=pow(int(primitive_root(q)),(q-1)//order,q);assert len(set(pow(z,j,q) for j in range(order)))==order
 I=pow(z,order//4,q);rt=pow(z,order//d,q)
 fv=np.array([sum((a+I*b)*pow(rt,k*x%d,q)+(a-I*b)*pow(rt,-k*x%d,q) for k,(a,b) in CK.items())%q for x in range(d)],dtype='int64')
 S=fv[reps].sum(axis=1)%q
 assert len(np.unique(S))==len(S)
 pairs=np.concatenate([(S[i:]+S[i])%q for i in range(len(S))])
 assert len(np.unique(pairs))==len(pairs),(m,len(np.unique(pairs)),len(pairs))
 print(m,'q',q,'order',order,'orbits',len(S),'pair sums',len(pairs),flush=True)
