"""Outside author's independent 3ebe tests: the full true end insertions, the common mark and two independent broad sets, their nonunitary marginals, and an idle reference."""
from itertools import product
from pathlib import Path
from collections import Counter
import hashlib,math,json,numpy as np
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=np.random.default_rng(902734);ct,ne=Counter(),Counter()
def ck(key,t,count=1):
 if not t: raise ArithmeticError(key)
 ct[key]+=count
def neg(key,t):
 if not t:raise ArithmeticError('failed adverse '+key)
 ne[key]+=1
def u(n):
 a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return np.linalg.qr(a)[0]
def norm(a):return np.linalg.norm(a)/math.sqrt(a.shape[0])
def unit(a):return a/norm(a)
def dga(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def ad(x):return np.kron(x.conj(),x)
def vec(x):return x.ravel(order='F')/math.sqrt(len(x))
here=Path(__file__).parent;p=here.parent.parent/'jan2-operator-half/literal_twosided_anti_return_complete_process_smoothing.md'
if not p.exists(): p=here/p.name
ck('exact_frozen_two_sided_source',hashlib.sha256(p.read_bytes()).hexdigest()=='3ebe64e893c5166e7ed7d4d3d6719048cffce61ca2d8c08e4633792924238ab3')
# Test both physical endpoint gauges by unrelated plus/minus changes. Unlike one insertion, both cross-block charges really contribute to the trace.
for n in (2,3,4,5,7):
 t=n*n;ident=np.eye(n);i=vec(ident);J=np.eye(t)-np.outer(i,i.conj());plus=u(n);minus=u(n)
 for rep in range(13):
  Qg=u(n);Pg=u(n);P=minus@Pg@plus.conj().T;Q=plus@Qg@minus.conj().T
  for x0,y0 in ((np.diag(np.linspace(.1,2.1,n)),dga(n)),(np.outer(u(n)[:,0],u(n)[:,1]),np.outer(u(n)[:,1],u(n)[:,0])),(u(n),dga(n)),(u(n),u(n))):
   X=minus@unit(x0)@minus.conj().T;Y=plus@unit(y0)@plus.conj().T
   TX,TY=ad(X),ad(Y.conj().T);AP=ad(P);AQ=ad(Q)
   val=abs(np.trace(Y.conj().T@Q@X@P))**2;tp=abs(np.trace(unit(y0).conj().T@Qg@unit(x0)@Pg))**2
   ck('explicit_physical_two_fibre_trace_after_two_independent_chart_changes',abs(val-tp)<5e-12 and abs(val-np.trace(TY@AQ@TX@AP))<8e-12)
   if n<4:
    sw=np.kron(AP,AQ).reshape(t,t,t,t).transpose(1,0,2,3)
    # close the two outgoing legs on the respective chosen endpoint operators, not as T_Y T_X on one leg.
    out=np.einsum('ai,bj,ijab->',TY,TX,sw);ck('uncompressed_real_full_M_tensor_M_swap_with_both_nonunitary_tests',abs(out-val)<8e-12)
   u0=np.trace(TY@J@AQ@J@TX@J@AP@J)+1
   if abs(u0-val)>.08:ne['dropping_scalar_traceless_transitions_after_second_general_endpoint_gives_wrong_true_score']+=1
# Exact r/N upper factor with full dependence between tapes. With independent copies it can be much smaller.
for n in (3,5,7,9,13):
 I=np.eye(n);x=np.arange(n);z=np.exp(2j*np.pi*x/n);weyls={p:np.roll(I,p[0],axis=0)*z**p[1] for p in product(range(n),repeat=2)}
 A=u(n);B=u(n);Q0=u(n);P0=u(n)
 for r in (1,max(1,n//3),n):
  X=A@np.diag(np.r_[np.ones(r)*math.sqrt(n/r),np.zeros(n-r)])@B;Y=unit(dga(n));cc=0;mm=0
  for aa,W in weyls.items():
   Q=Q0@W@P0;P=Q.conj().T@A;left=abs(np.trace(Y.conj().T@Q@X@P)/n)**2;right=r/n*np.trace(Y@Y.conj().T@Q@X@X.conj().T@Q.conj().T).real/n;ck('actual_Schatten_rank_fraction_prior_to_average_with_dependent_complement',left<=right+2e-12);cc+=left/n**2;mm+=right/n**2
  ck('independent_marginal_full_Q_twirl_needs_no_independent_P_leg',abs(mm-r/n)<4e-12 and cc<=r/n+4e-12)
 E=np.zeros((n,n));E[0,0]=math.sqrt(n)
 real=np.mean([abs(np.trace(E@W@E@W.conj().T)/n)**2 for W in weyls.values()]);ck('exact_achieved_one_over_N_bound_for_a_single_high_singular_direction',abs(real-1/n)<2e-13)
 neg('replacing_opposite_half_by_an_independent_broad_realization_removes_a_real_factor_of_N',real>2/n**2)
# Finite two-torus coloured coordinate labels control (6)--(7). Use arbitrary nonunitary X0, two actual independent finite Weyl distributions; compare with same index across both sides as an adverse variant.
for n,m in ((3,7),(4,7),(5,11),(7,13)):
 I=np.eye(n);x=np.arange(n);z=np.exp(2j*np.pi*x/n);Z=[np.roll(I,a,axis=0)*z**b for a,b in product(range(n),repeat=2)]
 U,V=u(n),u(n);AM=u(n);BM=u(n);X=AM@np.diag(np.linspace(.035,.99,n)**1.5)@BM;D=np.linalg.norm(X,2);a=norm(X)**2
 # rank-one positive coherent resolution with a full deformed frame at each end: n atomic projectors permitted to repeat as vectors at several distinct structural cells by splitting effects.
 pts1=np.array([(int(i*i+1)%m,int(2*i+1)%m) for i in x]);pts2=np.array([(int(i*3+2)%m,int(i*i+i+3)%m) for i in x]);deltas=(pts1[:,None,:]-pts2[None,:,:])%m
 marginal1=np.zeros((m,m));marginal2=np.zeros((m,m))
 for j in range(n):marginal1[tuple(pts1[j])]+=1/n;marginal2[tuple(pts2[j])]+=1/n
 bary=np.zeros((n,n));wrong=np.zeros((n,n));nearmean=0;masslists=[];sets=[]
 for _ in range(3):sets.append(rng.random((m,m))<.32)
 for j,L in enumerate(Z):
  for k,B in enumerate(Z):
   G=U.conj().T@(L@X@B)@V;w=abs(G)**2/n;ck('nonunitary_joining_positive_mass_a_and_two_D_squared_dominated_marginals',abs(w.sum()-a)<2e-13 and np.max(w.sum(1))<=D**2/n+2e-13 and np.max(w.sum(0))<=D**2/n+2e-13)
   bary+=w/n**4
   eta=np.zeros((m,m));np.add.at(eta,(deltas[:,:,0].ravel(),deltas[:,:,1].ravel()),w.ravel());masslists.append(eta)
   for subset in sets:
    # rho=one in max metric. For random t verify event split x outside E or y+t in expanded E.
    A=np.logical_or.reduce([np.roll(subset,(i,h),axis=(0,1)) for i,h in product((-1,0,1),repeat=2)])
    t1,t2=rng.integers(0,m,size=2);near=sum(eta[(t1+i)%m,(t2+h)%m] for i,h in product((-1,0,1),repeat=2));right=D**2*(marginal1[~subset].sum()+np.sum(marginal2*np.roll(A,(-t1,-t2),axis=(0,1))))
    ck('oriented_E_neighbourhood_and_offset_t_collision_uses_realized_same_nonunitary_joining',near<=right+2e-13)
  # Direct correlated choice B=L*; although both marginals of this kernel family are perfect designs, (5) need not hold.
  wrong+=abs(U.conj().T@L@X@L.conj().T@V)**2/(n*n*n)
 ck('entire_mean_two_independent_physical_groups_are_needed_a_mu_times_mu',np.max(abs(bary-a/n**2))<4e-13)
 neg('using_the_same_broad_group_on_either_side_of_nonunitary_X_need_not_give_product_barycentre',np.max(abs(wrong-a/n**2))>1e-5)
 for subset in sets:
  A=np.logical_or.reduce([np.roll(subset,(i,h),axis=(0,1)) for i,h in product((-1,0,1),repeat=2)])
  # Compute complete positive triple-marginal shifted event and the actual same-draw pair collision, without Monte Carlo.
  tri=sum(A[tuple((y+x0-z0)%m)] for y,x0,z0 in product(pts2,pts1,pts2))/n**3
  col=np.mean([sum(np.sum(v*np.roll(v,(i,h),axis=(0,1))) for i,h in product((-1,0,1),repeat=2)) for v in masslists])
  ck('integrated_same_joining_full_near_diagonal_bounded_by_triple_and_one_structural_masses',col<=D**2*(marginal1[~subset].sum()+tri)+2e-13)
# Idle reference exact experiment. Random finite process-unitaries act on the SAME sample in sum_i <Y_i,R_p X_i>. Test arbitrary Schmidt components, and a maximally coherent aligned family (independence false).
for n in (2,3,5):
 D=n*n;I=np.eye(n);xs=np.arange(n);z=np.exp(2j*np.pi*xs/n);Z=[np.roll(I,a,axis=0)*z**b for a,b in product(range(n),repeat=2)]
 # Full product family is an exactly depolarizing (process-space) adjoint. Draw one p=(a,b) shared by all ancilla components.
 ens=np.array([np.kron(P.T,Q) for P,Q in product(Z,Z)]);ev=1/D
 for t in (1,2,5,9):
  for rep in range(8):
   X=rng.normal(size=(t,D))+1j*rng.normal(size=(t,D));Y=rng.normal(size=(t,D))+1j*rng.normal(size=(t,D));X/=np.linalg.norm(X);Y/=np.linalg.norm(Y);w=np.einsum('ij,kjl,il->ki',Y.conj(),ens,X);rb=np.mean(abs(w.sum(axis=1))**2);bound=sum(np.sqrt(np.mean(abs(w)**2,axis=0)))**2
   ck('arbitrary_entangled_idle_reference_with_a_single_shared_sample_Minkowski_not_variance_addition',rb<=bound+2e-13 and bound<=ev*(np.sum(np.linalg.norm(X,axis=1)*np.linalg.norm(Y,axis=1)))**2+4e-13)
   # Explicit normalized maximally-entangled joint process and reference gives the correct density cap.
   output=[((np.eye(t)@X)@T.T).reshape(-1) for T in ens];amps=np.array([np.vdot(Y.ravel(),w0) for w0 in output]);ck('reference_bound_measures_the_actual_positive_output_density',abs(np.mean(abs(amps)**2)-rb)<2e-13)
 xx=u(D)[:,0];Y=np.array([xx,xx])/math.sqrt(2);z0=np.einsum('ij,kjl,il->ki',Y.conj(),ens,Y)
 neg('reference_components_with_the_same_sheet_can_interfere_constructively',np.mean(abs(z0.sum(axis=1))**2)>1.9*np.mean(abs(z0)**2,axis=0).sum())
ck('actual_mixed_sector_adversarial_witness_nonempty',ne['dropping_scalar_traceless_transitions_after_second_general_endpoint_gives_wrong_true_score']>0)
print(json.dumps({'checks':sum(ct.values()),'positive':dict(ct),'negative':dict(ne),'scope':'operator identities and true-dependency finite stress on genuine finite Weyl designs; analytic large-N sources audited separately, no single-pinned full return conclusion'},sort_keys=True,indent=2))
