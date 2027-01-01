"""Finite conditional-pressure kernels, source pinned. Product spins are model controls, not synthetic physical spectra."""
from fractions import Fraction as Q
from itertools import product,combinations
from random import Random
from math import gcd,prod,comb
from pathlib import Path
from collections import Counter,deque
import numpy as np,json,hashlib
root=Path(__file__).resolve().parent
pin='01d10db120c6bd7f9680ba86e0dd9c421f230543dbbace31ccb2219a23d15928'
if hashlib.sha256((root/'native_folded_gibbs_conditioning_joint_phase_coexistence.md').read_bytes()).hexdigest()!=pin:raise RuntimeError('source pin')
C=Counter();examples=[];rng=Random(62027)
def ck(k,t,n=1):
 if not t:raise ArithmeticError(k)
 C[k]+=n
def rot(x,p,a): return ((x<<a)|(x>>(p-a)))&((1<<p)-1)
def connected(p,D):
 return gcd(p,*[i-D[0] for i in D])==1
def masks(p,D,z):
 X=z&((1<<p)-1);Y=z>>p
 return sum((((~(rot(X,p,d)^Y))&((1<<p)-1))<<(k*p)) for k,d in enumerate(D))
def cut(z,p,D):
 X=z&((1<<p)-1);Y=z>>p
 return sum((rot(X,p,d)^Y).bit_count() for d in D)
for p in range(2,7):
 for k in range(2,p+1):
  for D in combinations(range(p),k):
   if not connected(p,D):continue
   v=[cut(z,p,D) for z in range(1,(1<<(2*p))-1)]
   ck('complete_vertex_cut_on_connected_circulant',min(v)==len(D),len(v))
p=30;D=(0,6,10,15)
for _ in range(1000):
 z=rng.randrange(1,(1<<(2*p))-1);ck('no_generator_pair_true_cut',cut(z,p,D)>=4)
for h in (1,2,3,5,6,10,15):
 X=sum(1<<j for j in range(0,30,30//h));s0=rng.choice(D);Y=rot(X,30,s0);z=X+(Y<<30)
 ck('stabilizer_periodic_subset_cut',cut(z,30,D)>=4)
def stat(z,p):
 ones=z.bit_count()
 return int(ones in (0,p) or (z&7)==5)   # joint nonlinear probe, not factored
def R(p,D):
 cfg=[]
 for z in range(1<<(2*p)):
  ok=masks(p,D,z);n=z.bit_count();b=3**(2*p-n)*4**n
  cfg.append((ok,b,stat(z,p)))
 return cfg
def Z(c,mask,tilt):
 num,den=tilt
 return sum(b*(num if h else den) for ok,b,h in c if ok&mask==mask)
for p,D in ((2,[0,1]),(3,[0,1]),(3,[0,1,2]),(4,[0,2,3]),(5,[0,2]),(6,[0,2,3])):
 c=R(p,D);d=p*len(D);end=(1<<d)-1
 choices=list(range(1,end)) if d<=12 else [rng.randrange(1,end) for i in range(200)]
 base0=Z(c,0,(1,1));bs=Z(c,end,(1,1));ck('free_and_diagonal_endpressures',base0==7**(2*p) and bs==3**(2*p)+4**(2*p))
 for t in ((1,1),(1001,1000),(999,1000)):
  b0=Z(c,0,t);bf=Z(c,end,t)
  for v in choices:
   n=v.bit_count();z=Z(c,v,t)
   ck('strict_intermediate_chord_survives_joint_tilt',z**d<b0**(d-n)*bf**n)
 for h in (Q(1,7),Q(1,2),Q(6,7)):
  pfree=Q(sum(b for _,b,q in c if q),base0);pdiag=Q(sum(b for ok,b,q in c if ok==end and q),bs)
  for g in (14,28):
   full=int(g*h);free=g-full;pr=[Q(1)]
   for prob in [pfree]*free+[pdiag]*full:
    vv=[Q(0)]*(len(pr)+1)
    for i,x in enumerate(pr):vv[i]+=(1-prob)*x;vv[i+1]+=prob*x
    pr=vv
   y=Q(23,22)
   ck('exact_synchronized_plus_product_cumulant',sum(z*y**i for i,z in enumerate(pr))==(1-pfree+y*pfree)**free*(1-pdiag+y*pdiag)**full)
   ck('full_joint_empirical_mixture_not_one_body_factorization',sum(i*z for i,z in enumerate(pr))/g==(free*pfree+full*pdiag)/g)
 ck('synchronized_Gibbs_not_unconditioned_Gibbs',Q(4**(2*p),3**(2*p)+4**(2*p))>Q(4,7))
# At large tilt the partial graph can win: small-tilt caveat is necessary in the proof.
p=2;D=[0,1];c=[]
for z in range(16):
 X=z&3;Y=z>>2;n=z.bit_count();H=int((X&1)==(Y&1) and (X&2)!=(Y&2))
 c.append((masks(p,D,z),3**(4-n)*4**n,H))
for mask in (1,):
 b=Z(c,0,(1000,1));f=Z(c,15,(1000,1));z=Z(c,mask,(1000,1))
 ck('overlarge_tilt_breaks_endpoint_chord',z**4>b**3*f)
# If subgroup generation is dropped, an entire disconnected component may activate separately at equal cost.
p=4;D=[0,2];d=8;c=R(p,D);E=sum(1<<(j*p+i) for j in range(2) for i in (0,2));e=E.bit_count()
ck('disconnected_full_component_destroys_strict_chord',Z(c,E,(1,1))**d==Z(c,0,(1,1))**(d-e)*Z(c,(1<<d)-1,(1,1))**e)
# Exact small N group of actual bare cat, with honest nonconstant cyclically invariant toy weights for uniformity.
S=np.array([[3,4],[2,3]],dtype=np.int64)
uniforms=0
for m in (2,4):
 A=np.linalg.matrix_power(S,m)-np.eye(2,dtype=np.int64)
 D=abs(int(A[0,0]*A[1,1]-A[0,1]*A[1,0]));gen=np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]]).T
 q=deque([(0,0)]);V={(0,0)}
 while q:
  v=q.popleft()
  for w in gen:
   z=tuple((np.array(v)+w)%D)
   if z not in V:V.add(z);q.append(z)
 V=np.array(sorted(V));keys=V[:,0]*D+V[:,1];n=len(V)
 def index(X):
  return np.searchsorted(keys,(X[...,0]%D)*D+X[...,1]%D)
 oo=[np.arange(n)]
 for k in range(1,m):oo.append(index(V[oo[-1]]@S.T))
 O=np.stack(oo);pi=np.ones(n,dtype=bool)
 for k in range(1,m):pi&=O[k]!=np.arange(n)
 weights=1+O.min(axis=0)%11
 ck('weights_exactly_cyclic',np.all(weights[O]==weights))
 real=(V[O]+D//2)%D-D//2;bits=np.all(real@S.T==np.roll(real,-1,axis=0),axis=-1)
 diffs=[np.zeros((n,n),dtype=np.int32) for i in range(m)]
 for i in range(m):
  for st in range(0,n,64):diffs[i][st:st+64]=index(V[None,:,:]-V[O[i,st:st+64]][:,None,:])
 allow=pi[None,:]&pi[:,None];rad=np.all((41*V)%D==0,axis=1)
 for z in diffs:allow&=~rad[z]
 for u in range(1,m+1):
  dur=np.zeros(n,dtype=int)
  for k in range(n):
   z=bits[:,k].tolist()
   if all(z):dur[k]=m;continue
   for i in range(m):
    if z[i] and not z[i-1]:
     j=1
     while z[(i+j)%m]:j+=1
     if j>=u:dur[k]+=j
  for T in range(1,m+1):
   h=[dur[z]>=T for z in diffs];k=np.sum(h,axis=0)
   good=(k==2)&allow;half=m//2
   totals=[int((weights[:,None]*weights[None,:])[good&h[i]&h[i+half]].sum()) for i in range(half)]
   ck('uniform_half_turn_coset_exact_with_nonflat_weights',len(set(totals))==1)
   if totals[0]>0:uniforms+=1;examples.append((m,u,T,totals))
ck('nonempty_half_turn_cosets_witness',uniforms>0)
# Boundary count loss (small v not equal original u) and fluctuation filter:
for m in range(16,190):
 for u in (3,7,13):
  k=m//u+1
  for j in (1,2,3):
   v=min(j,u);lengths=[rng.randrange(0,4*u) for _ in range(k)]
   full=sum(lengths);retained=sum(t-1 for t in lengths if t>=v+1)
   ck('sum_all_short_fragment_and_edge_losses',0<=full-retained<=(v+1)*k)
print(json.dumps({'pinned':pin,'controls':dict(sorted(C.items())),'total':sum(C.values()),'native_torus_coset_examples':examples,'scope':'weighted spins verify finite Gibbs/pressure identities and adverse examples; actual torus tests use deliberately arbitrary cyclic weights for the finite uniformity identity, not numerical high-clock native pairing.'},sort_keys=True))
