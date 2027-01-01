import sys,json,hashlib,math,itertools
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
import numpy as np
from scipy.linalg import polar,expm,block_diag
BASE=Path(__file__).resolve().parents[2];D0=BASE/'paired_rank_jan1'
C={};diag={}; rng=np.random.default_rng(4137)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for nm,h in (('native_soft_matrix_table_flux.md','7f9bbe89cae0ad12b24e797c6f85f42575af6cf4a63dc6fdd1c2fbce08c423dc'),('soft_table_moment_floor_addendum.md','b19e71fc6a543f1470e5e162003b1d2e324f79a51fb99ce525a30c56d25f2c0a')):
 ck('exact_source_binding',hashlib.sha256((D0/nm).read_bytes()).hexdigest()==h)
def hs(A,n):return np.vdot(A,A).real/n
def star(A):return A.swapaxes(-1,-2).conj()
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(r);return q*(z/abs(z))[None,:]
def herm(n):
 out=[np.eye(n,dtype=complex)]
 for i in range(n):
  for j in range(i):
   E=np.zeros((n,n),complex);E[i,j]=1;out += [np.sqrt(n/2)*(E+E.T),1j*np.sqrt(n/2)*(E-E.T)]
 for i in range(1,n):
  v=np.r_[np.ones(i),-i,np.zeros(n-i-1)];out.append(np.diag(v).astype(complex)*np.sqrt(n/(i*(i+1))))
 return np.array(out)
def frame(d,N,k,noise,spike):
 B=herm(d);D=d*k;B0=B[1:];A=[]
 if spike:
  W0=np.eye(N,dtype=complex)[:d,:];J=W0
 elif D>=N:
  J=haar(D)[:,:N] # actual compression from larger virtual rep
 else:
  J=haar(N)[:D,:] # coisometry into smaller virtual rep
 for X in B0:
  R=np.kron(X,np.eye(k if not spike else 1));Y=J.conj().T@R@J
  Z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));Y+=noise*(Z+Z.conj().T)/(2*np.sqrt(N));A.append(Y-np.trace(Y).real/N*np.eye(N))
 A=np.array(A);G=np.einsum('iab,jba->ij',A,A).real/N
 ev,v=np.linalg.eigh(G);assert min(ev)>1e-10
 A=np.einsum('ij,jab->iab',(v*ev**-.5)@v.T,A)
 return B,np.concatenate((np.eye(N)[None],A))
def evaluate(d,N,k,noise,spike):
 B,Sb=frame(d,N,k,noise,spike);r=d*d
 coeff=lambda X:np.einsum('aij,...ji->...a',B,X)/d
 S=lambda X:np.einsum('...a,aij->...ij',coeff(X),Sb)
 M=(np.sqrt(d)*np.eye(r)).reshape(r,d,d)
 ck('unital_isometric_complex_full_basis',np.max(abs(np.einsum('aij,bji->ab',Sb,Sb)/N-np.eye(r)))<2e-8)
 SM=S(M)
 K=np.einsum('aij,akj->ik',SM,SM.conj())/r
 K2=np.einsum('aji,ajk->ik',SM.conj(),SM)/r
 ck('true_two_physical_second_moments',np.max(abs(K-K2))<2e-9)
 ev,V=np.linalg.eigh(K);root=(V*np.sqrt(ev))@V.conj().T;h=hs(root-np.eye(N),N)
 ck('mandatory_unital_scalar_floor',min(ev)>=1/r-1e-9 and abs(np.trace(K)/N-1)<1e-9)
 md('max_physical_K',max(ev))
 # Auxiliary Haar integrated exactly via matrix-unit covariance, not author unitary basis.
 defect=S(M[:,None]@M[None,:])-SM[:,None]@SM[None,:]
 mu=hs(defect,N*r*r)
 # Direct coefficient-space intertwiner; left index defines action.
 T=star(S(M/np.sqrt(d))).reshape(d*d*N,N)/np.sqrt(d)
 J,_=polar(T);P=J@J.conj().T
 ck('direct_conjugate_coefficient_Gram',np.max(abs(T.conj().T@T-K))<2e-9)
 ck('Hellinger_polar_isometry_and_cost',np.max(abs(J.conj().T@J-np.eye(N)))<2e-9 and abs(hs(T-J,N)-h)<2e-9)
 Pi=[np.kron(X,np.eye(d*N)) for X in M]
 mu2=sum(hs(Y@T-T@X,N)/r for Y,X in zip(Pi,SM))
 ck('exact_bilinear_Haar_error_coefficient_rep',abs(mu-mu2)<2e-8)
 leak=sum(hs((np.eye(len(P))-P)@Y@J,N)/r for Y in Pi)
 ck('no_TS_product_unbounded_K_needed',leak<=2*(mu+h)+2e-9)
 # Invariant expectation by actual matrix-unit Haar superoperator.
 Ap=sum(Y@P@Y.conj().T for Y in Pi)/r
 E=Ap[:d*N,:d*N]
 ck('Haar_expectation_is_defining_times_multiplicity',np.max(abs(Ap-np.kron(np.eye(d),E)))<2e-9)
 ck('exact_conditional_variance_trace',abs(np.trace(Ap-Ap@Ap).real/N-leak)<2e-8)
 ee,vv=np.linalg.eigh(E);keep=ee>=.5;D=d*sum(keep);Qb=np.kron(np.eye(d),vv[:,keep]);Q=Qb@Qb.conj().T
 a=hs(P-Q,N)
 ck('quantized_two_sided_dimension_repair',a<=2*leak+2e-9 and abs(D-N)/N<=a+2e-9)
 if not D:return D
 W,_=polar(Qb.conj().T@J)
 ck('flexible_partial_isometry_correct_side',np.max(abs((W.conj().T@W if D>=N else W@W.conj().T)-np.eye(min(D,N))))<2e-9)
 ck('two_sided_polar_cost',hs(J-Qb@W,N)<=2*a+2e-9)
 L=(V*(1/np.maximum(np.sqrt(ev),.5)))@V.conj().T@J.conj().T
 ck('bounded_cut_inverse',np.linalg.norm(L,2)<=2+1e-9 and hs(L-J.conj().T,N)<=4*h+2e-9)
 ck('bounded_weighted_LT_remainder',sum(hs((np.eye(N)-L@T)@X,N)/r for X in SM)<=h+2e-9)
 rho=lambda X:np.kron(X,np.eye(D//d))
 F=lambda X:W.conj().T@rho(X)@W
 er=sum(hs(S(X)-F(X),N)/r for X in M)
 rev=sum(hs(rho(X)-W@S(X)@W.conj().T,N)/r for X in M)
 ck('bounded_compressed_table_and_reverse',er<=200*(mu+h)+1e-8 and rev<=300*(mu+h)+1e-8)
 for _ in range(2):
  U=haar(d);ck('F_honestly_contraction_on_unitary',np.linalg.norm(F(U),2)<=1+1e-8)
  Z=rng.normal(size=(r,r))+1j*rng.normal(size=(r,r));O=.8*Z/np.linalg.norm(Z,2)
  CM=np.einsum('ij,jab->iab',O,M)
  rev2=sum(hs(rho(X)-W@S(X)@W.conj().T,N)/r for X in CM)
  ck('arbitrary_HS_contraction_transfer_not_pointwise_op',rev2<=rev+1e-9)
  g=haar(N);gS=g@Sb@g.conj().T;Ag=np.einsum('aij,bji->ab',Sb,gS)/N
  z=1-hs(Ag,r)
  p0,_=polar(Ag)
  ck('plane_compression_and_polar_lift',hs(gS-np.einsum('ab,aij->bij',p0,Sb),N*r)<=2*z+1e-8)
  ck('row_Hellinger_adjoint_gap_pointwise',hs(g@root@g.conj().T-root,N)<=4*z+1e-8)
  if D>=N:
   gp=W@g@W.conj().T+np.eye(D)-W@W.conj().T;g0=g
  else:
   # independent fixed physical block basis, polar both sides.
   ww=star(W)@W;sv,us=np.linalg.eigh(ww);T0=np.concatenate((star(W),us[:,sv<.5]),axis=1)
   gb=star(T0)@g@T0;g0=T0@block_diag(polar(gb[:D,:D])[0],polar(gb[D:,D:])[0])@star(T0);gp=W@g0@star(W)
   ck('physical_shrink_polar_cost',hs(g-g0,N)<=8*(N-D)/N+1e-9)
  ck('actual_common_chart_intertwines',np.max(abs(gp@W-W@g0))<3e-8 and np.max(abs(gp@star(gp)-np.eye(D)))<3e-8)
  # Compute exact Haar transfer to factor and direct operator-Schmidt spectrum.
  def pr(X):
   k=D//d;return np.kron(np.trace(X.reshape(d,k,d,k),axis1=1,axis2=3)/k,np.eye(k))
  f=sum(hs(gp@rho(X)@star(gp)-pr(gp@rho(X)@star(gp)),D)/r for X in M)
  k=D//d;U0,s,V0=np.linalg.svd(gp.reshape(d,k,d,k).transpose(0,2,1,3).reshape(d*d,k*k)/np.sqrt(D),full_matrices=False)
  ck('Schmidt_exact_leakage_covariance',abs(f-(1-sum(s**4)))<2e-8)
  A=U0[:,0].reshape(d,d)*np.sqrt(d);B0=V0[0,:].reshape(k,k)*np.sqrt(k)
  prod=np.kron(polar(A)[0],polar(B0)[0])
  ck('physical_product_polar_not_abstract_chart',hs(gp-prod,D)<=4*f+1e-8)
 return D
found=set()
for d in (2,3,4):
 for k in (1,2,4):
  for shift in (-1,0,1):
   N=d*k+shift
   if N<d:continue
   for nz in (0,.025,.17):
    D=evaluate(d,N,k,nz,False);found.add(np.sign(D-N))
# Heavily localized true isometric charts, large K eigenvalue, no operator cap.
for d,N in ((2,23),(3,31),(4,37)):
 D=evaluate(d,N,1,0,True);found.add(np.sign(D-N))
ck('both_virtual_dimension_signs_seen',(-1 in found and 1 in found and 0 in found))
# Independent rectangular absolute value HS inequality, including rank-deficient examples.
for N,M in ((3,2),(4,9),(12,4),(12,12)):
 for _ in range(40):
  A=rng.normal(size=(N,M))+1j*rng.normal(size=(N,M));B=rng.normal(size=(N,M))+1j*rng.normal(size=(N,M));A[:,0]=0
  def root(X):
   v,w=np.linalg.eigh(X@X.conj().T);return (w*np.sqrt(np.maximum(v,0)))@w.conj().T
  ck('row_absolute_value_dilation_HS_bound',hs(root(A)-root(B),N)<=2*hs(A-B,N)+2e-8)
# Tracial finite repair entirely ambient-dimension agnostic. Build actual Weyl commutator,
# append identity padding; preserve angle sum and bound model cut sums after independent rank perturbations.
def comm(A,B):return A@B@star(A)@star(B)
def turn(A):
 a=np.angle(np.linalg.eigvals(A));return int(round(sum(a)/(2*np.pi)))
for N in (11,23,41,67):
 for m in (1,2,3):
  Z=np.diag(np.exp(2j*np.pi*m*np.arange(N)/N));X=np.roll(np.eye(N),1,axis=0).astype(complex);actual=comm(Z,X);t=turn(actual)
  ck('true_unpadded_Weyl_index',abs(t)==m)
  for b in (0,1,4,9):
   AA=block_diag(Z,np.eye(b));BB=block_diag(X,np.eye(b));D=N+b
   cc=comm(AA,BB);ck('padding_same_unwrapped_index_not_rescaled',turn(cc)==t)
   for rankA,rankB in ((1,1),(2,1),(2,3)):
    # Small-op corrections no branch crossing, then independently replace rank slots.
    P=haar(D);Q=haar(D);SA=AA@P@np.diag(np.exp(1j*rng.uniform(-.015,.015,D)))@star(P);SB=BB@Q@np.diag(np.exp(1j*rng.uniform(-.015,.015,D)))@star(Q)
    ck('true_small_operator_homotopy_cut_free',turn(comm(SA,SB))==t)
    a=np.r_[rng.uniform(-np.pi,np.pi,rankA),np.zeros(D-rankA)];bb=np.r_[rng.uniform(-np.pi,np.pi,rankB),np.zeros(D-rankB)]
    AM=SA@P@np.diag(np.exp(1j*a))@star(P);BM=SB@Q@np.diag(np.exp(1j*bb))@star(Q)
    cm=comm(AM,BM);actualrank=np.linalg.matrix_rank(cm-comm(SA,SB),tol=1e-7)
    ck('rank_repair_commutator_actual_rank',actualrank<=2*(rankA+rankB))
    ck('finite_Cayley_rank_interlacing_index_bound',abs(turn(cm)-t)<=actualrank)
# Trace anchor prevents factor scalar phases (not inferred from near-integrality alone).
for d in (3,7,13,21):
 for _ in range(30):
  H=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));H=(H+star(H))/(2*np.sqrt(d))
  A=expm(.25j*H);B=haar(d);C1=comm(A,B);tr=np.trace(C1)/d;z=tr/abs(tr)
  ck('exact_factor_trace_anchor_identity',np.max(abs(star(C1)@A-B@A@star(B)))<1e-9)
  ck('trace_anchor_eliminates_scalar_phase',abs(1-z)*abs(np.trace(A)/d)<=np.sqrt(hs(C1-z*np.eye(d),d))+1e-8)
# High-K adverse to replacing T by J inside product without bounded inverse.
for d in (100,1000,10000):
 p=np.r_[d/2,np.full(d-1,d/(2*(d-1)))];hh=np.mean((np.sqrt(p)-1)**2);w=np.mean((np.sqrt(p)-1)**2*p)
 ck('unweighted_Hellinger_cannot_control_weighted_product',w/hh>d/5)
 ck('clipped_inverse_weight_is_controlled',np.mean((1-np.minimum(1,2*np.sqrt(p)))**2*p)<=hh+1e-12)
 diag['uncontrolled_product_to_Hellinger_ratio']=float(w/hh)
print(json.dumps({'status':'PASS','scope':'Independent exact matrix-unit Haar moments, virtual dilation both signs and actual padded finite rank-interlacing; not proof of actual N→∞ winding hypotheses.','counts':C,'total':sum(C.values()),'diagnostics':diag},sort_keys=True,indent=2))
