"""Finite dense matrix controls for the simultaneous balanced-degree Lie frame (not proofs)."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations, combinations
import numpy as np
from math import factorial
def T(N,v):
 x,y=v; L=np.zeros((N,N),complex)
 for j in range(N): L[(j+x)%N,j]=np.exp(2j*np.pi*((pow(2,-1,N)*x*y+y*j)%N)/N)
 return L
def JJ(N,v,s):
 U=T(N,v);D=N**s
 return sum(np.kron(np.kron(np.eye(N**i),U),np.eye(N**(s-1-i))) for i in range(s))
def Bof(J):
 E=np.eye(len(J)); G=J.conj().T@J
 return np.kron(E,G)+np.kron(G.T,E)-np.kron(J.T,J.conj().T)-np.kron(J.conj(),J)
for N,s in ((3,1),(3,2),(3,3),(5,1),(5,2)):
 vlist=list(product(range(N),repeat=2));dim=N**(2*s)
 S=np.zeros((dim,dim),complex);Gc=np.zeros_like(S); panel={(1,0),(0,1),(N-1,0),(0,N-1)}; pterr=0.
 for v in vlist:
  j=JJ(N,v,s);b=Bof(j);S+=b/(N*N)
  if v in panel:Gc+=b/len(panel)
  minus=((-v[0])%N,(-v[1])%N)
  pterr=max(pterr,float(np.max(abs(b-Bof(JJ(N,minus,s))))))
 vals=np.linalg.eigvalsh(S);valsP=np.linalg.eigvalsh(Gc);ker=factorial(s)
 assert max(abs(vals[:ker]))<2e-10 and abs(vals[ker]-2)<2e-10
 assert max(abs(valsP[:ker]))<2e-10 and valsP[ker]>1/32
 print(f'N={N}, s={s}, Kdim={dim}, perm nullity={ker}, complete gap={vals[ker]:.9f}, four-axis panel gap={valsP[ker]:.9f}, ±check max={pterr:.2g}')
mats=[np.array([[.2,.15],[.15,.85]]),np.array([[.75,-.16],[-.16,.22]]),np.array([[.7,.1j],[-.1j,.05]]),np.array([[.1,.035j],[-.035j,.65]])]
def tF(ids):return sum(np.exp(-np.linalg.eigvalsh(sum(mats[i] for i in ids))))
for k in (2,3):
 iid=np.mean([tF(x) for x in product(range(4),repeat=k)]);distinct=np.mean([tF(x) for x in permutations(range(4),k)])
 assert distinct<iid
 print(f'noncommuting PSD without-replacement trace check m={k}: {distinct:.9f} < {iid:.9f}')
