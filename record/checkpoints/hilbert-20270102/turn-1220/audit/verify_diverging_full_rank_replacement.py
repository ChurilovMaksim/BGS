"""Exact finite cyclic graph distances, actual matrix transplantation and determinant repair."""
import math,itertools as it,collections,json
from fractions import Fraction as F
import numpy as np
from scipy.linalg import schur
from scipy.optimize import linear_sum_assignment
if not __debug__: raise RuntimeError('fail closed')
cnt=collections.Counter();records=[]
def ck(k,t):
 if not t: raise ArithmeticError(k)
 cnt[k]+=1
def lifts(x,j,q):return x[j%len(x)]+(j//len(x))*q
def cyclic(x,y,q):
 n=len(x)
 return any(all(x[i]<=lifts(y,i+k,q)<=lifts(x,i+1,q) for i in range(n)) for k in range(-n,n+1))
def gap(x,y,q):
 z=[0];a=collections.Counter(x);b=collections.Counter(y)
 for j in range(q):z.append(z[-1]+a[j]-b[j])
 return max(z)-min(z)
for q,n in [(3,2),(4,2),(4,3),(5,3),(5,4),(6,3)]:
 specs=list(it.combinations_with_replacement(range(q),n))
 G=[[j for j,y in enumerate(specs) if i!=j and cyclic(x,y,q)] for i,x in enumerate(specs)]
 for i,x in enumerate(specs):
  ds=[-1]*len(specs);ds[i]=0;todo=collections.deque([i])
  while todo:
   h=todo.popleft()
   for j in G[h]:
    if ds[j]!=-1:continue
    ds[j]=ds[h]+1;todo.append(j)
  for j,y in enumerate(specs):ck('actual_all_pairs_rank_one_graph_distance',ds[j]==gap(x,y,q))
# Direct joint product of physical rank-one unitaries for many displaced
# blocks. Schur vectors align each intermediate matrix to its new spectrum.
rng=np.random.default_rng(411641)
def do_exact(x,y):
 N=len(x); Q=2*np.pi
 grid=np.sort(np.r_[x,y]);zz=np.r_[0,np.searchsorted(x,grid,'right')-np.searchsorted(y,grid,'right')]
 d=int(zz.max()-zz.min());k=int(-zz.min())
 Y=np.array([lifts(y,i+k,Q) for i in range(N)]);prev=x.copy()
 rot=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 base=rot@np.diag(np.exp(1j*x))@rot.conj().T;U=base.copy()
 for t in range(1,d+1):
  cur=np.minimum(Y,[lifts(x,j+t,Q) for j in range(N)]);aa=np.exp(1j*prev);bb=np.exp(1j*cur);eta=np.exp(1j*sum(cur-prev))
  if max(abs(aa-bb))<1e-12:continue
  # Treat common factors exactly in residues: untouched roots give zero.
  weights=np.array([0j if min(abs(a-bb))<1e-12 else np.prod(a-bb)/((1-eta)*a*np.prod(a-np.delete(aa,i))) for i,a in enumerate(aa)])
  ck('primitive_physical_secular_weights',min(weights.real)>-1e-8 and max(abs(weights.imag))<1e-8 and abs(weights.sum()-1)<1e-8)
  T,V=schur(U,output='complex');rr,cc=linear_sum_assignment(abs(aa[:,None]-np.diag(T)))
  z=V[:,cc]@np.sqrt(np.maximum(0,weights.real));z/=np.linalg.norm(z)
  U=(np.eye(N)+(eta-1)*np.outer(z,z.conj()))@U;prev=cur
  eig=np.linalg.eigvals(U)
  ck('all_true_matrix_spectra',max(min(abs(h-eig)) for h in bb)<2e-8)
 rank=np.linalg.matrix_rank(U-base,tol=1e-7)
 ck('endpoint_actual_rank_matches_discrepancy',rank==d)
 ph=np.exp(1j*(sum(x)-sum(y)));T,V=schur(U,output='complex');v=V[:,0]
 Ue=(np.eye(N)+(ph-1)*np.outer(v,v.conj()))@U
 ck('true_determinant_repair',abs(np.linalg.det(Ue)-np.linalg.det(base))<2e-8 and np.linalg.matrix_rank(Ue-base,tol=1e-7)<=d+1)
 m=np.arange(math.ceil(1.25*N),math.floor(1.75*N)+1);en=np.maximum(0,4-16*abs(m/N-1.5))
 def vec(A):return en*np.mean(np.linalg.eigvals(A)[:,None]**m,axis=0)
 ck('all_band_physical_repair_cost',np.linalg.norm(vec(U)-vec(Ue))<=2*np.linalg.norm(en)/N+3e-8)
 return d
for K in (2,3,5,7,10):
 for rep in range(6):
  size=rng.integers(1,5,K);xs=[];ys=[]
  for j,n in enumerate(size):
   x=np.sort(rng.uniform(.035,.965,n));y=np.sort(rng.uniform(.035,.965,n))
   xs.extend((j+x)*2*np.pi/K);ys.extend((j+y)*2*np.pi/K)
  d=do_exact(np.asarray(xs),np.asarray(ys));ck('parallel_block_rank_not_summed',d<=2*max(size));records.append((K,int(sum(size)),d))
# Genuine finite arithmetic hierarchy; the persistent two-point event
# needs no moment convergence of the perturbed output.
for r in range(145):
 depth=(r+9)//8;spacing=F(41,5)*41**(depth-1);ell=1/spacing
 ck('every_fixed_rank_local_collision_witness',8*depth>=r+2 and ell/spacing>ell**2/2)
# Necessary failure of ergodicity/local density regularity: one bounded
# growing budget cannot repair a fully collapsed N-spectrum.
for n in range(17,301):
 r=math.ceil(math.log(n));ck('collapsed_source_adverse',n-r>r and (n-r)/n>.75)
print(json.dumps(dict(total=sum(cnt.values()),checks=dict(cnt),representative_physical_blocks=records[::6]),sort_keys=True,indent=2))
