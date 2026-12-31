if not __debug__: raise RuntimeError("normal verification required; optimized Python rejected")
from pathlib import Path
import math,hashlib,json,itertools
import numpy as np
from scipy.linalg import expm
src=Path(__file__).resolve().parents[1]/'operator-observe/native_macroscopic_unmeasured_weyl_observability_oracle_free.md'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='1199cc1072edd91d568c5948cd9b5f310efb959908bb0b5650cd1c3a37f06503'
rng=np.random.default_rng(856915); c={}; minima=1.;tight=0.;false_fixed=0;bad=0;tilings=0
def check(tag,y):
 if not y:raise AssertionError(tag)
 c[tag]=c.get(tag,0)+1
adj=lambda x:x.conj().T
# Overlapping, chronologically rotating, and random ragged-rank tests. The quantity compared is tested
# along individual vectors, not only the largest singular value of the end product.
for d,J in itertools.product((2,4,8),(2,5,14,39)):
 for k in range(10):
  v=rng.normal(size=d)+1j*rng.normal(size=d);v/=np.linalg.norm(v);w=v.copy();E=[];actual=0;unmon=0;Q=[]
  for i in range(J):
   z=(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)));unit=np.linalg.qr(z)[0]
   if k==0 and d==2:
    ang=.8*(i+1)/J;unit=np.array([[np.cos(ang),-np.sin(ang)],[np.sin(ang),np.cos(ang)]],complex)
   frame=unit[:,:max(1,(i+k)%(d-1)+1)]; P=frame@adj(frame);Q.append(P);err=w-P@w
   E.append(err);actual+=np.linalg.norm(err)**2;uerr=v-P@v;unmon+=np.linalg.norm(uerr)**2;w-=err
   check('individual_rejected_vector_duality', abs(np.vdot(v,err)-np.vdot(uerr,err))<2e-12)
  t=np.linalg.norm(w);check('squared_monitored_budget',abs(actual-(1-t*t))<2e-12)
  check('unmeasured_bound_dimension_rank_dates_free',abs(np.linalg.norm(v-w-sum(E)))<2e-13 and unmon+1e-10>=(1-t)/(1+t))
  bad+=int(np.linalg.norm(Q[0]@Q[-1]-Q[-1]@Q[0])>1e-3)
  tight=max(tight,float((1-t)/(1+t)/max(unmon,1e-20)))
# Centred square ring Weyl/Wigner basis; assemble exact finite commutator using two nonparallel jumps
# with ordinary centered midpoint phases, d+d' and d-d' folded modulo N. No prebuilt dynamics.
for n in (5,7,9):
 cen=np.arange(-(n//2),n//2+1);labs=list(itertools.product(cen,repeat=2))
 def W(a,b):
  j=np.arange(n);return np.diag(np.exp(2j*np.pi*b*(j+a/2)/n))@np.roll(np.eye(n),-int(a),axis=0)
 B=np.stack([W(a,b).ravel()/math.sqrt(n) for a,b in labs]).T
 A0=.7*W(1,0)+(.15+.31j)*W(1,1)+.19j*W(0,2);A=A0+adj(A0)
 G=adj(B)@(1j*n*(np.kron(A,np.eye(n))-np.kron(np.eye(n),A.T)))@B
 F=1+np.linalg.norm(np.array(labs),axis=1)
 check('modular_skew_two_axis_true_commutator',np.linalg.norm(G+adj(G))<1e-10)
 for sig in (.012,.24,.71):
  H=np.exp(sig*(F[:,None]-F[None,:]))*G
  D=(H+adj(H))/2; scaled=D/np.sqrt(F[:,None]*F[None,:])
  L=max(np.sum(abs(scaled),axis=1))/sig
  check('generator_true_form_schur_bound',np.linalg.eigvalsh(scaled)[-1]<=sig*L+1e-10)
  # A rigorous number for all radii 0<=sigma<=sig: apply the same bound to edge lengths as above,
  # with |exp(sigma(dF))-1| <= sigma |dF| exp(sig |dF|).
  delta=F[:,None]-F[None,:]; env=abs(G)*abs(delta)*np.exp(sig*abs(delta))/np.sqrt(F[:,None]*F[None,:])
  Cu=np.max(np.sum(env,axis=1))*1.001
  for t0 in (.02,.09):
   V=expm(t0*G); moving=np.exp(sig*np.exp(-Cu*t0)*F[:,None]-sig*F[None,:])*V
   check('shrinking_radius_through_true_folded_heatfree_kick',np.linalg.norm(moving,2)<1+1e-10)
   fixed=np.exp(sig*delta)*V;false_fixed+=int(np.linalg.norm(fixed,2)>1.002)
for n in (13,25,41,57,79,123,167,245):
 arr=np.arange(n*n);u,v=arr//n,arr%n
 idx=((3*u+2*v)%n)*n+(4*u+3*v)%n
 inv=np.empty(n*n,int);inv[idx]=arr
 d=np.hypot(np.minimum(u,n-u),np.minimum(v,n-v));r0=1
 for R in (.10*n,.23*n,.58*np.sqrt(n)):
  out=d>R
  # Empirical diagonal grid equality uses exact inverse and negative shifts; no assumption about period.
  for h,J,t0 in ((1,9,-7),(2,6,3),(4,7,-4),(5,8,2)):
   pos=arr.copy()
   for _ in range(abs(t0)):pos=(idx if t0>=0 else inv)[pos]
   allsum=np.zeros(len(arr),int);sparse=np.zeros((h,len(arr)),int)
   for it in range(h*J):
    pos=idx[pos];allsum+=out[pos];sparse[it%h]+=out[pos]
   check('exact_negative_window_residue_tiling',np.array_equal(allsum,sparse.sum(axis=0)))
   check('weighted_permutation_projector_removal_all_states',np.all((sparse>0).sum(axis=0)<=allsum))
   if sparse[:,1:].min()>0:
    check('nonvacuous_all_traceless_grid_leak',allsum[1:].min()>=h);tilings+=1
   check('scalar_bell_exception_is_necessary',allsum[0]==0 and max(allsum)>0)
  # For exact eigenoperator of a phased rotation around each label cycle, intensity is uniform
  # on that cycle, irrespective of covariance phases / basis. Verify lower bound from every window.
  notdone=np.ones(n*n,bool);notdone[0]=False;L0=int(np.ceil(5*np.log(n)))
  for k0 in np.flatnonzero(notdone):
   if not notdone[k0]:continue
   cyc=[];j0=k0
   while notdone[j0]:
    cyc.append(j0);notdone[j0]=False;j0=idx[j0]
   w=out[cyc].astype(float);r=len(w);block=sum(np.roll(w,-j) for j in range(L0))/L0
   check('cyclic_exact_unmeasured_charge_occupation',w.mean()>=min(block)-1e-13)
   minima=min(minima,float(w.mean()))
check('noncommuting_rotation_and_fixed_radius_negative',bad>40 and false_fixed>12 and tilings>15)
print(json.dumps(dict(source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),status='PASS',counts=c,total=sum(c.values()),noncommuting_configurations=bad,fixed_radius_counterexamples=false_fixed,allgrid_success=tilings,max_union_sharpness=tight,min_bare_cycle_exterior_fraction=minima),sort_keys=True,indent=2))
