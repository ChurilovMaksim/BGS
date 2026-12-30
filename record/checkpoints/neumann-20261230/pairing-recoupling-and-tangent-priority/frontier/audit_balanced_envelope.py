"""Physical incompatible-edge reduction at different dates, true coherent spans with intersections."""
if not __debug__: raise RuntimeError("normal verification required; optimized Python rejected")
from collections import Counter
import itertools,math,json,numpy as np
rng=np.random.default_rng(4130);c=Counter();E={};T=2*np.pi
def ck(k,t):
 if not t: raise AssertionError(k)
 c[k]+=1
def err(k,x,t):
 z=float(np.max(abs(x)));E[k]=max(E.get(k,0),z);ck(k,z<t)
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q
def ws(n): 
 j=np.arange(n);v=[]
 for a,b in itertools.product(range(n),repeat=2):
  w=np.zeros((n,n),complex);w[(j+a)%n,j]=np.exp(1j*T*(j+a/2)*b/n);v.append(w)
 return np.array(v)
def mode_ls(w,k,p):
 out=[]
 for a in range(k):
  e=np.eye(w.shape[1])
  for i in range(len(e)):
   out.append((np.einsum('ij,l->ijl',w[a],e[i]) if p==0 else np.einsum('il,j->ijl',w[a],e[i])).ravel()/np.sqrt(len(e)))
 return np.stack(out,axis=1)
def core_ls(w,p):
 g=[(np.einsum('ij,kl->ikjl',u,v) if not p else np.einsum('il,kj->ikjl',u,v)).ravel()/w.shape[1] for u in w for v in w]
 return np.stack(g,axis=1)
def fullspan(q):
 u,s,_=np.linalg.svd(q,full_matrices=False);m=s>max(s[0]*2e-12,1e-14)
 return u[:,m]@u[:,m].conj().T
for n in [3,5,7,9]:
 W=ws(n);H=haar(n)
 for j,k in [(-5,3),(0,0),(7,-2),(-2,-2)]:
  A=np.linalg.matrix_power(H,j);B=np.linalg.matrix_power(H,k)
  X=A@W@A.conj().T;Y=B@W@B.conj().T
  for x,y in [(1,1),(2,2),(2,3),(4,1)]:
   l=mode_ls(X[[2,4,0,1]],x,0);r=mode_ls(Y[[3,0,5,1]],y,1)
   err('literal_unshared_spectator_orthogonal_synthesis',l.conj().T@l-np.eye(l.shape[1]),4e-13)
   K=l.conj().T@r;s=np.linalg.svd(K,compute_uv=False)
   ck('different_date_partial_Bell_cross_overlap',s[0]<=np.sqrt(x*y)/n+1e-12)
   for i in range(x):
    for h in range(y):
     Kij=K[i*n:(i+1)*n,h*n:(h+1)*n];err('every_cross_block_scaled_unitary',Kij.conj().T@Kij-np.eye(n)/n**2,4e-13)
   if x==y==1:err('single_distinct_date_equals_one_over_N',s[0]-1/n,1e-13)
  if n<=7:
   for ls in [[0],[0,2],[0,2,4]]:
    L=core_ls(X[ls],0);R=core_ls(Y[ls],1)
    K=L.conj().T@R
    ck('true_crossed_matching_tensor_core_outside_w_sigma',np.linalg.norm(K,2)<=len(ls)/n+1e-12)
    G=np.stack([L[:,0],R[:,0]],axis=1)
    err('nonorthogonal_stationary_permutation_lines_genuine',G.conj().T@G-np.array([[1,1/n],[1/n,1]]),3e-13)
    for u in (L,R):
     P0=u@np.eye(len(ls)**2,1);u0=u-P0@(P0.conj().T@u)
     err('remove_own_stationary_before_cross_Gram',u0[:,0],3e-13)
# Exact commuting intersections + small incompatible product, without replacing pairwise almost
# commutation by exact commutation. Explicit sharp 1/(1-d) for two overlapping lines.
for a in [.00001,.001,.02,.08]:
 I=np.eye(9);u=I[:,[0,1,2]];v=I[:,[0,3,4]] # exact commuting nonzero intersection e0
 w=np.stack([I[:,3],a*I[:,1]+np.sqrt(1-a*a)*I[:,6]],axis=1)
 # w shares e3 with v, commutes v, tiny angle product with u
 W=[u,v,w];P=[x@x.T for x in W];E0=fullspan(np.concatenate(W,axis=1));m=sum(P)
 ck('commuting_true_overlap',np.linalg.norm(P[0]@P[1],2)>.99)
 err('exact_commutation_not_angle_small',P[1]@P[2]-P[2]@P[1],1e-14)
 err('noncommuting_but_small',np.linalg.norm(P[0]@P[2],2)-a,1e-14)
 ck('spanning_projection_lower_GAM_with_genuine_intersections',np.min(np.linalg.eigvalsh(m/(1-a)-E0))>=-2e-13)
 # malicious almost commuting near coincident vectors have nearly invisible difference direction
 z=np.stack([I[:,0],np.sqrt(1-a*a)*I[:,0]+a*I[:,7]],axis=1)
 Ez=fullspan(z);mz=z@z.T
 ck('near_commuting_in_place_of_exact_commuting_is_false',np.min(np.linalg.eigvalsh(2*mz-Ez))<-.9)
# block Gram total with two different dates / actual unremoved non-orthogonality; check factor independent L
for n in [3,5]:
 W=ws(n);U=haar(n)
 for ls in [[0,1],[0,1,4]]:
  for L in [2,3,5]:
   synth=[[],[]]
   for j in range(1,L+1):
    A=np.linalg.matrix_power(U,j);X=A@W[ls]@A.conj().T
    for p in [0,1]:synth[p].append(core_ls(X,p)[:,1:]/np.sqrt(L))
   a,b=[np.concatenate(x,axis=1) for x in synth]
   ck('all_different_date_cross_Gram_no_horizon_factor',np.linalg.norm(a.conj().T@b,2)<=len(ls)/n+1e-12)
   q=np.concatenate([a,b],axis=1);ck('two_combined_core_Gram_one_plus_delta_not_sum',np.linalg.norm(q.conj().T@q,2)<=max(np.linalg.norm(a,2)**2,np.linalg.norm(b,2)**2)+len(ls)/n+1e-12)
print(json.dumps(dict(total=sum(c.values()),counts=c,max_errors=E,scope='actual finite crossed tensor masks including arbitrary independent propagation dates; no numerical substitute for native analytic oscillatory bound'),indent=2,sort_keys=True))
