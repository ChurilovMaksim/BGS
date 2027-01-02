"""Finite constituent checks: actual integer anti-root grids, root-conditioning boundaries, noncommutative seam and selection traps."""
import itertools,math,json
from fractions import Fraction as F
import numpy as np
from numpy.linalg import norm
q=np.random.default_rng(20270102);tau=2*math.pi
# exact matrices/translation periods for the native L
L=(3,-4,-2,3);I=(1,0,0,1)
def mult(A,B):return (A[0]*B[0]+A[1]*B[2],A[0]*B[1]+A[1]*B[3],A[2]*B[0]+A[3]*B[2],A[2]*B[1]+A[3]*B[3])
def det(A):return A[0]*A[3]-A[1]*A[2]
def sh(A,c):return(A[0]+c,A[1],A[2],A[3]+c)
def powL(h):
 a=I
 for _ in range(h):a=mult(a,L)
 return a
card=0;ratios=[]
for h in range(1,151):
 P=powL(h);source=det(sh(P,1));huge=abs(det(sh(powL(2*h),-1)));assert huge==source*abs(det(sh(P,-1)))
 m=h//2;R=powL(m)
 if h%2==0:
  t=R[0]+R[3];assert sh(P,1)==tuple(i*t for i in R) and source==t*t
 else:
  T=mult(R,sh(L,1));t=sh(P,1)[0]//T[0];assert sh(P,1)==tuple(t*i for i in T) and source==8*t*t
 card+=1; ratios.append(float(F(source,huge)))
assert ratios[-1]<1e-100
# Exhaust an actual small anti-root coset lattice; grid formula at native odd h has offsets /q from ker(L+I).
cores=[(x,y) for x in range(8) for y in range(8) if ((4*x-4*y)%8==0 and (-2*x+4*y)%8==0)];assert len(cores)==8
def grid(q,odd):
 den=8*q;off=cores if odd else [(0,0)];return den,[(8*i+x,8*j+y) for (x,y) in off for i in range(q) for j in range(q)]
boxes=0;adverse=0
for q0,odd in [(5,True),(6,False),(29,True),(34,False)]:
 n,G=grid(q0,odd);ss=set(G)
 for h in range(24):
  a,b=[int(x) for x in q.integers(0,n,2)];wx,wy=[int(x) for x in q.integers(max(2,n//3),n,2)];dx,dy=G[int(q.integers(0,len(G)))];delta=max(min(dx,n-dx),min(dy,n-dy))/n;w=min(wx,wy)/n
  S={(x,y) for x,y in G if (x-a)%n<wx and (y-b)%n<wy};assert S
  TT={((x+dx)%n,(y+dy)%n) for x,y in S};assert TT<=ss and len(TT)==len(S)
  frac=len(S^TT)/len(S);assert frac<=16*(delta+1/q0)/w;boxes+=1
  if S!=TT:adverse+=1
# Direct complex unitary four-body swap — conditional same labels in the plus/minus pair exact vs false variance from decoupling.
adj=lambda A:A.conj().T
U=lambda n:np.linalg.qr(q.normal(size=(n,n))+1j*q.normal(size=(n,n)))[0]
swap=lambda n:np.eye(n*n).reshape(n,n,n,n).transpose(1,0,2,3).reshape(n*n,n*n)
amp=0;mr=0.;false=0
for n in (2,3,4,5):
 A=np.diag(np.exp(1j*tau*np.arange(n)/n));B=np.roll(np.eye(n,dtype=complex),1,axis=0);W=[np.linalg.matrix_power(B,i)@np.linalg.matrix_power(A,j) for i in range(n) for j in range(n)];S=swap(n)
 for _ in range(7):
  e,f,d=U(n),U(n),U(n);s=t=0.
  for i,u in enumerate(W):
   for j,v in enumerate(W):
    z1=np.trace(f@v@d@e@u);z2=np.trace(S@np.kron(e@u,f@v@d));mr=max(mr,abs(z1-z2));s+=abs(z1)**2;t+=abs(z2)**2;amp+=1
  assert abs(s/len(W)**2-1)<1e-10 and abs(t-s)<1e-9
 if n==2:
  adv=np.mean([abs(np.trace(u@u))**2 for u in W]);assert abs(adv-4)<1e-12;false+=1
# Elementary counterexample if one forgets nonabelian simplicity: binary parity triple has all pair projections full.
triples=[(x,y,x^y) for x,y in itertools.product(range(2),repeat=2)];assert all(len({tuple(z[i] for i in c) for z in triples})==4 for c in itertools.combinations(range(3),2)) and len(triples)==4
print(json.dumps(dict(exact_native_antigrid_indices=card,last_grid_fraction=ratios[-1],conditional_grid_box_tests=boxes,nontrivial_translate_examples=adverse,noncommuting_folded_swap_values=amp,maximum_seam_residual=mr,first_design_diagonal_counterexample=false,abelian_pair_projection_counterexample=1),sort_keys=True,indent=2))
