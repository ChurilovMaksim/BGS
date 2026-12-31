if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
import numpy as np,itertools,math,json,hashlib,pathlib
from scipy.linalg import block_diag
base=pathlib.Path(__file__).resolve().parent
proof_name='native_closed_all_permutation_planck_pairing_span_and_cylindrical_dictionary_escape.md'
required_sha='b49cdee991a1f92b334cc58d3d785a96d57fe224dc3cfda064a2687d98f36e04'
paths=[base/proof_name,base.parent.parent/'mathematics'/'fixed-map'/proof_name]
present=[p for p in paths if p.is_file()]
if not present: raise RuntimeError('missing exact proof source: '+proof_name)
if any(hashlib.sha256(p.read_bytes()).hexdigest()!=required_sha for p in present): raise RuntimeError('source drift')
src=present[0];sha=required_sha
rng=np.random.default_rng(4134845);cnt={};neg={};eps={}
def ck(k,y):
 if not y:raise AssertionError(k)
 cnt[k]=cnt.get(k,0)+1
def err(k,x):
 eps[k]=max(eps.get(k,0),float(x));ck(k,x<1e-8)
def bad(k,y):
 if y:neg[k]=neg.get(k,0)+1
A=lambda x:x.conj().T
unit=lambda n:np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def W(n,a,b):
 j=np.arange(n);return np.roll(np.diag(np.exp(2j*np.pi*b*j/n)),a,axis=0)
def bell_edge(n,nsites,ix,jx,mats):
 spectator=[k for k in range(nsites) if k not in (ix,jx)]
 g=[]
 for M in mats:
  X=M.ravel()/np.sqrt(n);Y=np.kron(X[:,None],np.eye(n**(nsites-2))).reshape((n,)*nsites+(-1,))
  g.append(np.transpose(Y, list(np.argsort([ix,jx]+spectator))+[nsites]).reshape(n**nsites,-1))
 return np.concatenate(g,axis=1)
def ran(X):
 u,s,_=np.linalg.svd(X,full_matrices=False)
 return u[:,s>1e-9]
for n in (2,3,4,5,7):
 w=np.array([W(n,a,b) for a,b in itertools.product(range(n),repeat=2)])
 for H in (2,3,5,9):
  U=unit(n)
  for ko in range(8):
   l,k=rng.integers(1,min(n+2,n*n),2);p,q=rng.choice(len(w),l,replace=False),rng.choice(len(w),k,replace=False)
   V1=np.linalg.matrix_power(U,-H+ko);V2=np.linalg.matrix_power(U,2*H+ko+1)
   ma=V1@w[p]@A(V1);mb=V2@w[q]@A(V2)
   a=bell_edge(n,3,0,1,ma);b=bell_edge(n,3,0,2,mb)
   Z=A(a)@b
   for i,x in enumerate(ma):
    for j,y in enumerate(mb):
     block=Z[i*n:(i+1)*n,j*n:(j+1)*n]
     err('actual_different_date_partial_Bell_cross_contraction',np.linalg.norm(block-y.T@x.conj()/n))
     bad('reversing_partial_Bell_product_changes_contraction',np.linalg.norm(block-x.conj()@y.T/n)>.02)
   ck('coherent_full_pair_span_block_norm',np.linalg.norm(Z,2)<=np.sqrt(k*l)/n+1e-10)
   mm=bell_edge(n,3,0,1,ma[:1]);nn=bell_edge(n,3,0,2,mb[:1])
   err('single_edge_shared_endpoint_exact_flat_singulars',max(abs(np.linalg.svd(A(mm)@nn,compute_uv=False)-1/n)))
# Explicit full balanced physical space, including r=3 where multiple compatible partial pairings intersect.
for n,r,H in ((2,2,4),(3,2,4),(2,3,3),(3,2,6)):
 sites=2*r;d=n**sites;mean=[];full=[];red=[];w=np.array([W(n,a,b) for a,b in itertools.product(range(n),repeat=2)])
 U=unit(n);perms=list(itertools.permutations(range(r)));cores=[];scalar=[];L=2*H+1;idx=[0,1]
 for perm in perms:
  def make(labels,tm):
   V=np.linalg.matrix_power(U,tm);x=np.array(1.,complex)
   ordered=[]
   for i,j in enumerate(perm):
    v=V@w[labels[i]]@A(V);x=np.tensordot(x,v/np.sqrt(n),axes=0);ordered.extend((i,r+j))
   return np.transpose(x,np.argsort(ordered)).ravel()
  vac=make([0]*r,0)
  scalar.append(vac)
  X=[np.stack([make(labels,-t) for labels in itertools.product(idx,repeat=r) if any(labels)],axis=1) for t in range(L)]
  Y=np.concatenate(X,axis=1)/np.sqrt(L)
  mean.append(Y);cores.append(X);red.append(np.linalg.norm(Y,2)**2)
 for i in range(len(perms)):
  for k in range(i+1,len(perms)):
   rel=[perms[i].index(perms[k][a]) for a in range(r)]; remaining=set(range(r));cycles=0
   while remaining:
    ix=next(iter(remaining));cycles+=1
    while ix in remaining:remaining.remove(ix);ix=rel[ix]
   err('partial_matching_vacuum_Gram_with_true_cycles',abs(np.vdot(scalar[i],scalar[k])-n**(cycles-r)))
   for j in range(L):
    for h in range(L):
     ck('all_different_time_multicore_Gram_bounds',np.linalg.norm(A(cores[i][j])@cores[k][h],2)<=len(idx)/n+1e-9)
  XX=mean[i];err('exact_vacuum_subtraction_on_each_matching',np.linalg.norm(A(XX)@scalar[i]))
  bad('other_permutation_scalar_not_orthogonal',any(abs(np.vdot(scalar[i],scalar[k]))>1e-4 for k in range(len(perms)) if i!=k))
 mass=np.linalg.norm(np.concatenate(mean,axis=1),2)**2
 C=max(np.linalg.norm(A(x)@y,2) for i,x in enumerate(mean) for j,y in enumerate(mean) if i!=j)
 ck('multi_synthesis_uses_max_not_sum_of_own_norms',mass<=max(red)+(len(perms)-1)*C+1e-8)
 # Static intersections including disjoint cylinder and genuine vac. Every projection pair either commutes or small.
 for it in range(8):
  canv=[np.column_stack((scalar[i],cores[i][0])) for i in range(len(perms))];lsts=[]
  for i in range(r):
   for j in range(r):
    S=bell_edge(n,sites,i,r+j,[w[rng.integers(1,n*n)]])
    allc=[v for v in canv if np.linalg.norm((v@A(v))@(S@A(S))-(S@A(S))@(v@A(v)))<1e-8]
    if allc:
     Q0=ran(np.concatenate(allc,axis=1));err('old_commuting_range_sum_reduces_new',np.linalg.norm(Q0@A(Q0)@(S@A(S))-(S@A(S))@(Q0@A(Q0))))
    canv.append(S);lsts.append(S)
  span=ran(np.concatenate(canv,axis=1));G=ran(np.stack(scalar,axis=1))
  err('every_exact_permutation_is_in_joint_span',np.linalg.norm(G-span@A(span)@G))
  if r>=2:
   Z=bell_edge(n,sites,0,r,[w[0]]);uu=np.linalg.svd(A(G)@Z,full_matrices=True)[2]
   vv=Z@A(uu)[:,-1];bad('zero_edge_cylinder_contains_Haar_complement',np.linalg.norm(A(G)@vv)<1e-9)
# Genuine commuting subspaces with exact intersections and independently chosen nearly transverse blocks.
# Check the claimed induction on an actual finite family where it is genuinely nonvacuous.
for d in (9,12,16,24):
 for it in range(30):
  E=np.eye(d,dtype=complex);u=unit(4)
  alpha=rng.uniform(.0001,.02);z=(np.cos(alpha)*E[:,3:7]+np.sin(alpha)*E[:,0:4]@u)
  Z=ran(z); elems=[E[:,[0,1]],E[:,[1,2]],E[:,[7,8]],Z]
  e0=ran(np.concatenate(elems[:-1],axis=1));p=e0@A(e0)
  norms=[np.linalg.norm(A(x)@Z,2) for x in elems[:-1]]
  # For the last projector choose only the two actually noncommuting old ones; the other is exactly orthogonal.
  q=ran(elems[2]);zs=ran(Z-q@A(q)@Z);cross=np.linalg.norm(A(e0)@zs,2);delta=max(norms)
  ck('commute_or_small_inductive_angle_bound',cross<=np.sqrt(3)*delta+1e-10)
  S=np.concatenate(elems,axis=1);s=np.linalg.svd(S,compute_uv=False);L=s[s>1e-9].min()**2
  ck('true_span_with_exact_intersections_coercive',L>=1-cross-1e-9)
  # Incorrect rule "all pairs approximately commute" is contradicted by tiny angles of nearly equal lines.
  a=E[:,0];b=np.cos(alpha)*a+np.sin(alpha)*E[:,1];sig=np.linalg.svd(np.stack((a,b),1),compute_uv=False)[-1]
  bad('near_commutation_alone_not_enough',sig**2<.001 and np.linalg.norm(np.outer(a,a)@np.outer(b,b)-np.outer(b,b)@np.outer(a,a))<.04)
for L,H,J in itertools.product(range(17,45),(2,3,5,8),(9,17,21)):
 for t0 in (-7,0,8):
  ts=np.arange(t0,t0+L);cl=[[t for t in block if t%H==r] for lo in range(0,L,J) for block in (ts[lo:lo+J],) for r in range(H)]
  ys=[x for c0 in cl for x in c0]
  ck('residue_schedule_covers_exactly_once',sorted(ys)==list(ts))
  ck('only_range_of_proved_lags_used',all(H<=abs(a-b)<=J for v in cl for a,b in itertools.combinations(v,2)))
if min(neg.values())<5 or len(neg)!=4:raise AssertionError(neg)
print(json.dumps({'status':'PASS','source':sha,'counts':cnt,'total':sum(cnt.values()),'negative':neg,'max_errors':eps,'scope':'finite true Choi/Gram/synthesis/circle identities. Does not fit analytic large-N rates, which are proved in the source.'},indent=2,sort_keys=True))
