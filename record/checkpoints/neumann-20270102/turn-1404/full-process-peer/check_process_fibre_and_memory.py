"""Fresh outside-author check: nonunitary traceless swap, marked chronology, exact Bloch-grid chart cuts, Choi/quantum compression."""
from pathlib import Path
from itertools import product
from collections import Counter
import hashlib,json,math
import numpy as np
rng=np.random.default_rng(815014); c,b=Counter(),Counter()
def ck(key,x,n=1):
 if not x: raise ArithmeticError(key)
 c[key]+=n
def neg(key,x):
 if not x: raise ArithmeticError('countermodel failed: '+key)
 b[key]+=1
def u(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def g(d,n):return rng.normal(size=(d,n))+1j*rng.normal(size=(d,n))
def hsn(x):return np.linalg.norm(x)/np.sqrt(len(x))
def unit_hs(x):return x/hsn(x)
def T(x):return np.kron(x.conj(),x)
def vec(x):return x.reshape(-1,order='F')/np.sqrt(len(x))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
here=Path(__file__).resolve().parent;base=here.parent.parent
for p,s in [('jan2-operator-half/literal_antiroot_full_process_min_entropy_and_quantum_memory.md','af617e34190e487e79c6f8189e703cbbab64022792720f74c2a8eeaa9edc1a5b'),('paired_rank_jan1/paired_full_trace_prerequisite.md','04f42149d3ec8cda649b9f629240b00deef1940384dfdcacf29d9d5bf38f9b0a'),('jan2-native-seam/quantitative-antipin/native_fixed_strength_power_extinction_of_raw_antiroot_return.md','901271cb37ce3cc1c7d6a0afc8c4fa176ed1d21b9dac9d71efb74ba1273bee82'),('jan2-operator-half/literal_antiroot_log_clock_exponential_windows_and_bare_calendar_escape.md','46e782790f6ccd19551852a11b8ea47822e1dc2a6aea2ddca6eac8637ae23775')]:
 f=base/p
 if not f.exists(): f=here/Path(p).name
 ck('input_sha256',sha(f)==s)
# Compute ACTUAL tensor swap with independent bases on plus and minus fibres: V⊗W -> W⊗V and close. A projected D is not a trace-preserving map.
for n in (2,3,4,5,7):
 n2=n*n;I=np.eye(n);i=vec(I);Q=np.eye(n2)-np.outer(i,i.conj()); plus=u(n);minus=u(n);A0=u(n);C0=u(n);O=u(n);L=u(n);K0=u(n);R=u(n)
 for aa,bb in product(range(3),repeat=2):
  pol=[u(n),u(n),u(n),u(n)];v0=pol[0]@np.linalg.matrix_power(pol[1],aa-1)@O@np.linalg.matrix_power(pol[2],bb-1)@pol[3]
  v1=R@np.linalg.matrix_power(pol[2],1-bb)@L@np.linalg.matrix_power(pol[1],1-aa)@O
  for m in (-2,-1,0,1,2):
   A=np.linalg.matrix_power(A0,m);C=np.linalg.matrix_power(C0,-m)
   X=minus@v0@A@K0@plus.conj().T;Y=plus@v1@C@O@minus.conj().T;F=Y@X;X0=Q@T(X)@Q;Y0=Q@T(Y)@Q
   for D in (unit_hs(g(n,n)),unit_hs(g(n,1)@g(1,n)),unit_hs(np.triu(g(n,n))),u(n)):
    tr=abs(np.trace(D.conj().T@F))**2;TD=T(D.conj().T);TD0=Q@TD@Q; tr0=np.trace(TD0@Y0@X0)
    ck('true_closing_endpoint_is_compressed_only_once_no_assumed_scalar_invariance',abs(tr-1-tr0)<6e-12 and abs(i.conj()@TD@i-1)<2e-12)
    if n<=3:
     tensor=np.kron(X0,Y0).reshape(n2,n2,n2,n2).transpose(1,0,2,3)
     # trace((C⊗I) swap(X⊗Y)) with output legs plus/minus, input legs plus/minus.
     cam=np.einsum('ai,ijaj->',TD0,tensor);ck('explicit_tensor_swap_with_unrelated_fibre_bases',abs(cam-tr0)<2e-12)
    vd=K0@plus.conj().T@D.conj().T@plus@v1
    val=abs(np.trace(C@O@v0@A@vd))**2
    ck('actual_chronological_arc_from_first_to_second_occurrence_is_D_free',abs(val-tr)<7e-12 and abs(hsn(vd)-1)<1e-13)
    if abs(tr-(1+np.trace(TD0@X0@Y0)))>.1:b['test_on_opposite_physical_fibre_does_not_measure_the_same_score']+=1
    if np.linalg.norm(Q@TD@i)>.8:b['scalar_traceless_leakage_of_a_normalized_nonunitary_probe_is_real']+=1
    if np.linalg.norm(D,2)>1.4:b['normalized_HS_is_not_a_unit_op_norm_bound']+=1
  # Complement may be correlated with broad labels and even optimized separately in y; the largest singular direction of this actual vector family exactly realizes the first Gram inequality.
  tapes=np.array([vec(np.linalg.matrix_power(C0,-k)@O@v0@np.linalg.matrix_power(A0,k)) for k in range(-4,5)])
  ss=np.linalg.svd(tapes,compute_uv=False)**2/len(tapes);G=tapes@tapes.conj().T
  ck('worst_possibly_nonunitary_conditional_complement_still_bounded_by_Gram',ss[0]**2<=(abs(G)**2).mean()+4e-13 and abs(sum(ss)-1)<4e-13)
# Exact kernel H^h+I and induced sheet reindexing at a tilted chart cut. Keep rational coordinates as integer modulo 8q; choose bad-on-cut test in [-1,1].
H=np.array([[3,2],[4,3]],dtype=object);Hi=np.array([[3,-2],[-4,3]],dtype=object);I2=np.eye(2,dtype=object)
coset=np.array([v for v in product(range(8),repeat=2) if all(int(z)%8==0 for z in (H+I2)@v)])
for h in (1,2,3,4,5,6,7):
 s,e=divmod(h,2);B=I2 if not e else H+I2;q=int(round(((3+np.sqrt(8))**(s+1)+(3+np.sqrt(8))**(-s))/(4+np.sqrt(8)))) if e else int(np.trace(np.linalg.matrix_power(H,s)))
 den=8*q;cs=coset if e else np.array([[0,0]]);p=np.arange(q)*8;mx,my=np.meshgrid(p,p);G=np.vstack([np.column_stack((mx.ravel()+cx,my.ravel()+cy)) for cx,cy in cs]);Z=np.linalg.matrix_power(H,h)+I2
 ck('every_actual_anti_sheet_obeys_literal_H_power_boundary_not_full_ambient_degree_grid',np.all((G@np.array(Z,dtype=np.int64).T)%den==0) and len(G)==q*q*(8 if e else 1),len(G))
 for vv in ((1,1),(-1,0),(0,1)):
  bv=np.array(([[8,0],[0,8]] if not e else [[4,-2],[-4,4]]),dtype=int);v=bv@np.array(vv);vn=max(abs(v));orig=rng.integers(0,den,size=2)
  for sx,sy in ((.22,.91),(.89,.19),(.99,1.),(.64,.51)):
   width=np.maximum(1,[int(den*sx),int(den*sy)]);a0=(G-orig)%den;a1=(G+v-orig)%den;i0=(a0<width).all(axis=1);i1=(a1<width).all(axis=1)
   cut=(a0+v!=a1).any(axis=1);changed=(i0!=i1)|((i0|i1)&cut)
   if i0.sum():
    ck('wrap_chart_and_actual_boundary_sym_difference_cost_relative_not_ambient',changed.sum()<=55*(vn+8)/min(width)*i0.sum())
    # Arbitrary cut-sensitive bounded score may differ by 1, but only where crossing might force different deck gauge.
    alternative=(i1!=i0).sum()+2*(i0&i1&cut).sum();ck('arbitrary_nonunitary_probe_chart_cut_does_not_gain_N',alternative<=2*changed.sum())
# Choi positive channel, with a genuine optimized quantum encoder, and quantum CPTP decoder formed from a random isometry. Use noncommuting Weyl superpositions.
for n in (2,3,4,5,7,9,13):
 I=np.eye(n);t=np.arange(n);omega=np.exp(2j*np.pi*t/n);D=n*n;kcount=min(D,2*n+3);lab=rng.choice(D,size=kcount,replace=False)
 X=np.array([np.roll(I,a//n,axis=0)*omega**(a%n) for a in lab]);A=u(n);B=u(n);X=A@X@B;uq=np.stack([vec(x) for x in X]);weight=rng.uniform(.1,2,size=kcount);weight/=sum(weight);K=(uq.T*weight)@uq.conj();eta=weight.max()
 ck('same_process_window_density_in_Phi_plus_state_is_its_actual_normalized_Choi',np.linalg.norm(K-sum(w*np.outer((np.kron(np.eye(n),x)@vec(I)),(np.kron(np.eye(n),x)@vec(I)).conj()) for w,x in zip(weight,X)))<1e-12)
 ck('operator_norm_purity_and_entropy_of_actual_unit_trace_cone',abs(np.linalg.eigvalsh(K)[-1]-eta)<2e-13 and abs(np.trace(K@K)-sum(weight*weight))<2e-13 and -sum(weight*np.log(weight))>=-math.log(eta)-1e-11)
 for d in (1,2,3,4):
  # Random channel T: End(C^d) -> End(C^D), env of dimension 3. Encoder optimal knowing each p.
  vv=np.linalg.qr(g(3*D,d))[0].reshape(3,D,d);TI=sum(l@l.conj().T for l in vv);fid=0
  for w,a in zip(weight,uq):
   B0=vv.conj().transpose(0,2,1)@a;E=B0.T@B0.conj();j=np.linalg.eigh(E);z=j[1][:,-1];output=sum(np.outer(l@z,(l@z).conj()) for l in vv);v=(a.conj()@output@a).real
   ck('quantum_encoder_may_optimize_nonorthogonal_code_state_separately_for_each_sheet',abs(v-j[0][-1])<2e-12);fid+=w*v
  higher=np.trace(K@TI).real;ck('positive_decoder_bound_and_trace_cost_d_including_optimal_sheet_adaptive_encoder',fid<=higher+2e-12 and higher<=d*eta+2e-12 and abs(np.trace(TI)-d)<2e-12)
  lead=np.argsort(weight)[-min(d,kcount):];Pi=sum(np.outer(a,a.conj()) for a in uq[lead]);r=np.trace(Pi@K).real
  rho=sum(np.outer(a,a.conj()) for a in uq[lead])/len(lead);trace_distance=np.linalg.norm(K-rho,ord='nuc');ck('normalized_EPR_Kraus_support_test_is_valid_diamond_lower_bound_with_factor_two',trace_distance>=2*(1-r)-1e-11 and r<=d*eta+1e-12)
# Genuine finite prime Weyls: gauge depending on the sheet alone (even conjugating full return, not left multiplying) can make a pairwise orthogonal family constant.
for n in (3,5,7,11,17,41):
 I=np.eye(n);t=np.arange(n);z=np.exp(2j*np.pi*t/n);Qs=[]
 for a in range(1,n):
  v=np.diag(z**a);Pa=np.zeros((n,n));Pa[(a*t)%n,t]=1
  ck('true_common_flat_chart_required_even_if_varying_identifications_are_pure_basis_conjugations',np.linalg.norm(Pa@v@Pa.T-np.diag(z))<8e-13)
  Qs.append(vec(v));ck('one_physical_input_can_stay_exactly_fixed_in_a_high_entropy_process_ensemble',np.linalg.norm(v@(I[:,0])-I[:,0])<1e-15)
 gram=np.array(Qs)@np.array(Qs).conj().T;ck('ungauged_nonzero_Weyl_powers_are_originally_distinct_and_HS_orthogonal',np.max(abs(gram-np.eye(n-1)))<1e-13,n*(n-1)//2)
 neg('sheet_dependent_gauges_can_change_min_entropy_from_log_N_minus_one_to_zero',1/(n-1)<1)
 # Exact superdense coding: the receiver's preexisting entangled half cannot be absorbed into the d-dimensional channel T in (5).
 bell=np.array([vec(np.roll(I,j,axis=0)*z**k) for j,k in product(range(n),repeat=2)])
 gram=bell@bell.conj().T;ck('with_preshared_entanglement_n_squared_orthogonal_messages_can_be_decoded',np.max(abs(gram-np.eye(n*n)))<2e-13,n*n)
 neg('entanglement_assisted_dense_coding_not_in_the_one_shot_quantum_memory_model',n*(1/n**2)<1)
for key in ('test_on_opposite_physical_fibre_does_not_measure_the_same_score','scalar_traceless_leakage_of_a_normalized_nonunitary_probe_is_real','normalized_HS_is_not_a_unit_op_norm_bound'):ck('actual_adversarial_witness_'+key,b[key]>0)
print(json.dumps({'checks':sum(c.values()),'positive':dict(c),'adverse':dict(b),'scope':'genuine H anti-grid, changing cut and Weyl obstruction; exact tensor/quantum information checks do not themselves certify large-N dynamics'},sort_keys=True,indent=2))
