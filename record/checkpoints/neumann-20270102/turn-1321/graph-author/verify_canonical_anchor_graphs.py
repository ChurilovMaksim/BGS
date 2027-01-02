"""Finite diagnostics for the actual bare mesh and masked Gram algebra. They do not prove physical long-time estimates."""
from pathlib import Path
import hashlib,itertools,math,json
from collections import Counter
from fractions import Fraction as Q
import numpy as np
C=Counter();M=Counter()
def ck(s,v,n=1):
 if not v:raise ArithmeticError(s)
 C[s]+=n
def anti(s,v):
 if not v:raise ArithmeticError('surviving mutant '+s)
 M[s]+=1
P=Path(__file__).parent
ck('frozen_graph_proof',hashlib.sha256((P/'native_canonical_cross_anchor_graph_erasure.md').read_bytes()).hexdigest()=='2e74b30c43d6bf39b1a7211a64b69137a7dfc8033943f9c029ab6c727e72dad1')
L=np.array([[3,-4],[-2,3]],dtype=object);I2=np.eye(2,dtype=object);LL=np.array([[3,4],[2,3]],dtype=object);a=0;b=1;lam=3+math.sqrt(8)
for t in range(1,111):
 A=np.linalg.matrix_power(L,t);J=np.linalg.matrix_power(LL,t);G=A@A-I2;det=int(abs(G[0,0]*G[1,1]-G[0,1]*G[1,0]));ck('native_Pell_mesh_exact_every_two_clock',np.array_equal(A-J,b*(L-LL)) and det==32*b*b);ck('exact_unimodular_left_factor_not_coordinate_swap',np.array_equal(A@(A-J),G));
 if t<=3:
  # Exact common denominator is 8u, numerators have x even, y unrestricted. Verify entire toral lift selection, not just determinant.
  K=8*b;rangeK=np.arange(K);xx,yy=np.meshgrid(rangeK,rangeK,indexing='ij');raw=np.array([xx.ravel(),yy.ravel()],dtype=int);GO=np.asarray(G,dtype=int)
  ok=((GO@raw)%K==0).all(axis=0);ck('actual_membership_entire_fine_lattice',np.array_equal(ok,(raw[0]%2)==0),len(ok)); anti('swapped_short_axis',np.any(ok!=((raw[1]%2)==0)))
  base=raw[:,ok];arr=base.copy();keep=np.ones(arr.shape[1],dtype=bool)
  for ell in range(1,2*t+1):
   z=(arr+K//2)%K-K//2;keep&=(abs(z).max(axis=0)*17<K);zold=(base+K//2)%K-K//2;state=np.linalg.matrix_power(np.asarray(L,dtype=int),ell-1)@zold[:,keep];ck('joint_no_carry_exact_consecutive_window',np.all(state==z[:,keep]),np.count_nonzero(keep));ck('actual_stable_strip_count_with_perimeter',np.count_nonzero(keep)<50*(1+b+b*b*lam**(-ell)))
   arr=np.asarray(L,dtype=int)@arr%K
  for R in [1,2,3,5,7,9,15,34,41]:
   kx=np.abs((base+K//2)%K-K//2);ball=np.sum(np.sum(kx**2,axis=0)<=R*R)
   ck('all_single_time_bare_disk_rows_exact',ball<=4*(1+R)**2)
 if t==2:
  K=8*b;B=raw[:,ok];LLi=np.asarray(L,dtype=int);m=len(B.T);idx={(int(x),int(y)):j for j,(x,y) in enumerate(B.T)};perm=np.array([idx[(int(x),int(y))] for x,y in (LLi@B%K).T]);ps=[np.arange(m)]
  for j in range(1,2*t):ps.append(perm[ps[-1]])
  # Exact boolean union over all reroot dates (small complete native frame), no summation over repeated matches.
  dif=B[:,None,:]-B[:,:,None];dif=(dif+K//2)%K-K//2;close=abs(dif).max(axis=0)*17<K;g=close & close[np.ix_(perm,perm)];union=np.zeros_like(g);mult=np.zeros_like(g,dtype=int)
  for pp,qq in itertools.product(ps,repeat=2):mat=g[np.ix_(pp,qq)];union|=mat;mult+=mat
  ck('true_reroot_union_includes_every_short_orbit',all(union[np.arange(m),pp].all() for pp in ps));ck('both_boolean_graph_degree_bounds',max(union.sum(axis=0).max(),union.sum(axis=1).max())<=16*g.sum(axis=1).max());anti('double_counted_graph_union',np.any(mult>1) and int(mult.sum())>int(union.sum()));
 a,b=b,6*b-a
rng=np.random.default_rng(887341)
for n in (3,6,9,20,40):
 for z in range(66):
  w=rng.uniform(size=n)*np.exp(2j*np.pi*rng.uniform(size=n));D=(rng.uniform(size=(n,n))<rng.uniform(.02,.85))*rng.uniform(size=(n,n));Mr=D*np.exp(2j*np.pi*rng.uniform(size=(n,n)));op=np.linalg.svd(D,compute_uv=False)[0];m2=float(np.sum(abs(w)**2));sel=abs(w@Mr@w.conj());dense=abs(w)@D@abs(w);ck('arbitrary_mask_phase_vs_nonnegative_operator',sel<=dense+2e-13 and dense<=op*m2+2e-12);ck('two_scope_directed_nonnegative_Schur',op<=math.sqrt(max(D.sum(axis=1))*max(D.sum(axis=0)))+2e-12)
 for i in range(1,n):
  star=np.zeros((n,n));star[:i,0]=1;sing=np.linalg.svd(star,compute_uv=False)[0];ck('directed_column_star_sharp_Schur',abs(sing-math.sqrt(i))<1e-12)
  if i>1:anti('row_maximum_alone_bounds_operator',sing>max(star.sum(axis=1)))
for eta in [Q(j,10000) for j in range(1,168)]:
 for z in [eta*Q(j,11) for j in range(11)]:ck('quantitative_canonical_clock_exponent',1+(1+z)-(2+eta)<0);ck('two_dimensional_ball_parameter',1+(2-2*(Q(1,2)-z/2))-(2+eta)<0)
# Check deck/mod-fundamental invariance of the actual anchor extraction; negative inverse branch shares the center.
for d in range(1,11):
 A=np.linalg.matrix_power(L,d);inv=np.linalg.matrix_power(LL,d);A1=I2-A;det=int(A1[0,0]*A1[1,1]-A1[0,1]*A1[1,0]);adj=np.array([[A1[1,1],-A1[0,1]],[-A1[1,0],A1[0,0]]],dtype=object)
 for v in itertools.product(range(-3,4),repeat=2):
  n=np.array(v,dtype=object);r=adj@n;ck('short_anchor_inverse_phase_branch_center',np.all((I2-inv)@r==(-inv@n)*det))
  for dz in ((1,1),(-1,0),(0,3)):
   rp=adj@(n+A1@np.array(dz));ck('prescribed_true_deck_representative_conjugacy',np.all(rp-r==det*np.array(dz)))
print(json.dumps({'checks':sum(C.values()),'counters':dict(sorted((s,int(v)) for s,v in C.items())),'negative_witnesses':dict(sorted(M.items())),'scope':'complete small true structural fixed grids and nonlinear observable algebra; not all physical long-time traces'},sort_keys=True,indent=2,default=int))
