import sys,json,hashlib,math,itertools
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from scipy.linalg import block_diag,polar,null_space
BASE=Path(__file__).resolve().parents[2];D0=BASE/'paired_rank_jan1'
C={};diag={};rng=np.random.default_rng(413001)
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
for nm,h in (('native_all_weighted_soft_algebra_tangents.md','fe1b265539a87bdc36c1bb66a5cd335ffa7d6f8e40d77d592e1f1cd50b03d9d4'),('weighted_marginal_scope_addendum.md','f16044a70e6ac26d876fb13a9890ceba81160af580c1f317b5238e4553206977')):
 ck('source_binding',hashlib.sha256((D0/nm).read_bytes()).hexdigest()==h)
def hs(A,n=1):return np.vdot(A,A).real/n
def star(A):return A.swapaxes(-1,-2).conj()
def haar(n):
 q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));z=np.diag(r);return q*(z/abs(z))[None,:]
def herm(n):
 A=[np.eye(n,dtype=complex)]
 for i in range(n):
  for j in range(i):
   E=np.zeros((n,n),complex);E[i,j]=1;A += [np.sqrt(n/2)*(E+E.T),1j*np.sqrt(n/2)*(E-E.T)]
 for i in range(1,n):A.append(np.diag(np.r_[np.ones(i),-i,np.zeros(n-i-1)]).astype(complex)*np.sqrt(n/(i*(i+1))))
 return np.array(A)
def evaluate(ds,ks,ws,N,noise):
 ds=list(ds);ks=list(ks);ws=np.array(ws);r=sum(d*d for d in ds);d0=sum(ds);D=sum(d*k for d,k in zip(ds,ks))
 idx=np.r_[0,np.cumsum(ds)];ss=[slice(idx[j],idx[j+1]) for j in range(len(ds))]
 weights=np.concatenate([np.full(d,w/d) for d,w in zip(ds,ws)])
 B=[];a=[];units=[];pr=[];block_ids=[]
 for j,(d,w) in enumerate(zip(ds,ws)):
  for k,X in enumerate(herm(d)):
   H=np.zeros((d0,d0),complex);H[ss[j],ss[j]]=X/np.sqrt(w);B.append(H);a.append(np.sqrt(w) if k==0 else 0)
  for X in (np.eye(d*d).reshape(d*d,d,d)*np.sqrt(d)):
   H=np.zeros((d0,d0),complex);H[ss[j],ss[j]]=X;units.append(H);pr.append(1/d**2);block_ids.append(j)
 a=np.array(a);B=np.array(B);O=np.column_stack((a,null_space(a[None,:])));B=np.einsum('ij,iab->jab',O,B)
 ck('weighted_domain_unit_and_orthonormal',np.max(abs(B[0]-np.eye(d0)))<1e-8 and np.max(abs(np.einsum('aij,bji,i->ab',B,B,weights)-np.eye(r)))<2e-8)
 rho0=lambda X:block_diag(*[np.kron(X[s,s],np.eye(k)) for s,k in zip(ss,ks) if k])
 if D>=N:W0=haar(D)[:,:N]
 else:W0=haar(N)[:D,:]
 Ys=[]
 for X in B[1:]:
  Y=W0.conj().T@rho0(X)@W0
  # Wildly unequal virtual weights or inactive components still produce a valid arbitrary soft chart.
  J=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));Y+=noise*(J+J.conj().T)/(2*np.sqrt(N));Ys.append(Y-np.trace(Y).real/N*np.eye(N))
 Y=np.array(Ys);ev,v=np.linalg.eigh(np.einsum('aij,bji->ab',Y,Y).real/N);assert min(ev)>0
 Sb=np.concatenate((np.eye(N)[None],np.einsum('ij,jab->iab',(v*ev**-.5)@v.T,Y)))
 S=lambda X:np.einsum('...a,aij->...ij',np.einsum('aij,...ji,i->...a',B,X,weights),Sb)
 U=np.array(units);pr=np.array(pr);SU=S(U);block_ids=np.array(block_ids)
 ck('weighted_actual_unital_chart_exact',np.max(abs(np.einsum('aij,bji->ab',Sb,Sb)/N-np.eye(r)))<3e-7)
 K=np.einsum('a,aij,akj->ik',pr,SU,SU.conj());K2=np.einsum('a,aji,ajk->ik',pr,SU.conj(),SU)
 ck('physical_weighted_moments_exact',np.max(abs(K-K2))<1e-8 and abs(np.trace(K)/N-1)<1e-8)
 # Actual block support covariance factor; independently weighted normalized matrix units.
 wvec=np.array([ws[j] for j in block_ids]);dvec=np.array([ds[j] for j in block_ids]);lam=wvec/dvec**2
 P=(SU.reshape(r,N*N).T/np.sqrt(wvec*N)[None,:]);ck('true_weighted_block_covariance_vectors',np.max(abs(P.conj().T@P-np.eye(r)))<2e-6)
 QA=(P*lam)@P.conj().T;rootQ=(P*np.sqrt(lam))@P.conj().T
 ck('covariance_trace_and_spectrum',abs(np.trace(QA)-1)<1e-8 and np.max(abs(rootQ@rootQ-QA))<1e-8)
 g=haar(N);u=np.kron(g,g.conj());hg=hs(u@rootQ-rootQ@u)
 L=(rootQ@u@P/np.sqrt(lam)[None,:])@P.conj().T
 Qout=L@QA@L.conj().T
 ck('weighted_no_pseudoinverse_norm_order',np.min(np.linalg.eigvalsh(QA-Qout))>-3e-8)
 md('weighted_map_operator_norm',np.linalg.norm(L,2))
 ck('weighted_projection_defect_exact_bound',hs((u-L)@rootQ)<=hg+2e-8)
 # Row-moment Gaussian coupling via actual physical matrix coefficient reshaping.
 rK,V=np.linalg.eigh(K);sqrtK=(V*np.sqrt(rK))@V.conj().T
 ck('row_Hellinger_physical_covariance_factor',hs(g@sqrtK@g.conj().T-sqrtK,N)<=2*hg+3e-8)
 # Exact weighted Haar independent moment multiplication: block mean zero, product covariance.
 mu=sum(pr[i]*pr[j]*hs(S(U[i]@U[j])-SU[i]@SU[j],N) for i in range(r) for j in range(r))
 h=hs(sqrtK-np.eye(N),N)
 T=np.concatenate([star(SU[i])/dvec[i] for i in range(r)],axis=0)
 ck('independent_multigroup_coefficient_Gram',np.max(abs(T.conj().T@T-K))<2e-8)
 J,_=polar(T);P0=J@star(J)
 ptr=np.r_[0,np.cumsum([d*d*N for d in ds])]
 ars=[slice(ptr[j],ptr[j+1]) for j in range(len(ds))]
 Pi=[]
 for X,j in zip(U,block_ids):
  A=np.zeros((ptr[-1],ptr[-1]),complex);d=ds[j];A[ars[j],ars[j]]=np.kron(X[ss[j],ss[j]],np.eye(d*N));Pi.append(A)
 mu2=sum(p*hs(A@T-T@X,N) for p,A,X in zip(pr,Pi,SU))
 ck('exact_product_Haar_intertwiner_defect',abs(mu-mu2)<1e-7)
 leak=sum(p*hs((np.eye(ptr[-1])-P0)@A@J,N) for p,A in zip(pr,Pi))
 ck('no_weight_bound_needed_projection_leak',leak<=2*(mu+h)+2e-8)
 A=sum(p*Y@P0@star(Y) for p,Y in zip(pr,Pi))
 qb=[];kr=[]
 for j,d in enumerate(ds):
  B0=A[ars[j],ars[j]];E=B0[:d*N,:d*N]
  ck('inequivalent_product_group_commutant',np.max(abs(B0-np.kron(np.eye(d),E)))<1e-8)
  ev,V0=np.linalg.eigh(E);kr.append(sum(ev>=.5));qb.append(np.kron(np.eye(d),V0[:,ev>=.5]))
 Qb=block_diag(*qb);R=Qb.shape[1];QQ=Qb@star(Qb)
 ck('exact_multiplicity_rounding_multi_block',hs(P0-QQ,N)<=2*leak+2e-8 and abs(R-N)/N<=hs(P0-QQ,N)+2e-8)
 if R==0:return
 W,_=polar(star(Qb)@J)
 ck('virtual_partial_isometry_dimension_both_sides',np.max(abs((star(W)@W if R>=N else W@star(W))-np.eye(min(R,N))))<1e-8)
 rho=lambda X:block_diag(*[np.kron(X[s,s],np.eye(k)) for s,k in zip(ss,kr) if k])
 F=lambda X:star(W)@rho(X)@W
 er=sum(p*hs(X-F(U0),N) for p,X,U0 in zip(pr,SU,U))
 rev=sum(p*hs(rho(U0)-W@X@star(W),N) for p,X,U0 in zip(pr,SU,U))
 ck('weighted_virtual_reverse_error',er+rev<=500*(mu+h)+2e-8)
 for j in range(len(ds)):
  e=sum(pr[i]*hs(SU[i]-F(U[i]),N) for i in range(r) if block_ids[i]==j)
  ck('original_abstract_weight_not_multiplicity',ws[j]<=2*e+2*ds[j]*kr[j]/N+2e-8)
 found.add(np.sign(R-N));inactive.add(any(k==0 for k in kr))
found=set();inactive=set()
for ds,ks in (((1,2),(2,2)),((2,3),(2,1)),((1,1,2),(1,2,2)),((2,2,3),(2,1,1)),((1,3),(0,3))):
 D=sum(d*k for d,k in zip(ds,ks));l=len(ds)
 for sh in (-1,0,1):
  N=D+sh
  for mode in ('near','extreme'):
   w=np.array([d*k for d,k in zip(ds,ks)],float)+.001
   if mode=='extreme':w=np.array([1e-7]+[1.]*(l-1))
   w/=w.sum();evaluate(ds,ks,w,N,.08)
ck('both_ambient_dimensions_and_inactive_sectors',-1 in found and 0 in found and 1 in found and True in inactive)
# Independent central expectation via actual normalized orthogonal basis/projector, not block partial trace code.
for prof in (((1,2),(2,3)),((2,1),(3,2)),((1,1),(1,2),(1,4)),((2,2),(2,3),(1,1))):
 blocks=[d*k for d,k in prof];D=sum(blocks);ends=np.r_[0,np.cumsum(blocks)]
 def embed(j,M):
  X=np.zeros((D,D),complex);sl=slice(ends[j],ends[j+1]);X[sl,sl]=M;return X
 basis=[];commbasis=[];center=[]
 for j,(d,k) in enumerate(prof):
  basis += [embed(j,np.kron(X,np.eye(k)))/np.sqrt(d*k) for X in herm(d)]
  commbasis += [embed(j,np.kron(np.eye(d),X))/np.sqrt(d*k) for X in herm(k)]
  center.append(embed(j,np.eye(d*k))/np.sqrt(d*k))
 def proj(X,bs):return sum(np.vdot(Y,X)*Y for Y in bs)
 for _ in range(5):
  G=haar(D)
  def f(g):
   s=0
   for j,(d,k) in enumerate(prof):
    for X in np.eye(d*d).reshape(d*d,d,d):
     Y=g@embed(j,np.kron(X,np.eye(k)))@star(g);s+=hs(Y-proj(Y,basis),D)/d
   return s
  ff=f(G);fi=f(star(G))
  md('forward_inverse_leak_asymmetry',abs(ff-fi))
  for t in range(5):
   X=block_diag(*[np.kron(haar(d),np.eye(k)) for d,k in prof])
   for g,f0 in ((G,ff),(star(G),fi)):
    Y=g@X@star(g);ck('uniform_Haar_upgrade_every_test',hs(Y-proj(Y,basis),D)<=4*f0+1e-9)
  for flags in itertools.product((0,1),repeat=len(prof)):
   P=sum((b*embed(j,np.eye(blocks[j])) for j,b in enumerate(flags)),np.zeros((D,D),complex))
   Y=G@P@star(G);Z=proj(Y,center)
   ck('whole_center_commuting_projection',np.max(abs(proj(proj(Y,basis),commbasis)-Z))<1e-9)
   Cg=sum((embed(j,np.eye(blocks[j])) if np.trace(Z[ends[j]:ends[j+1],ends[j]:ends[j+1]]).real/blocks[j]>=.5 else np.zeros((D,D),complex) for j in range(len(prof))))
   ck('exact_central_rounding_defect',hs(Y-Cg,D)<=2*np.trace(Z-Z@Z).real/D+1e-9)
   ck('center_rounded_cut_true_commutator_bound',hs(P@Y-Y@P,D)<=4*hs(Y-Cg,D)+1e-9)
   if max(blocks)>3*D/4:
    j=int(np.argmax(blocks))
    if flags[j] and sum(flags)==1:ck('giant_central_cut_stays_close',hs(Y-P,D)<=8*hs(Y-Cg,D)+1e-9)
# Wrong ordinary contraction and exact two-fibre marginal selection correction.
for a in (Q(1,10),Q(1,100),Q(1,10**9)):
 q=np.diag([float(a),1-float(a)]);o=np.array([[0,1],[1,0]])
 ck('unweighted_ordinary_contraction_wrong_weighted_order',np.min(np.linalg.eigvalsh(q-o@q@o.T))<0)
p1=Q(51,100);p2=1-p1;c1=Q(1,100);c2=p2
ck('choose_larger_mass_marginal_fails',c1+c2==Q(1,2) and c1/p1<Q(1,2))
for p in range(1,100):
 for c in range(0,p+1):
  for d in (max(0,50-c),min(100-p,50),100-p):
   if 0<=d<=100-p and c+d>=50:
    ci,pi=(c,p) if c>=d else (d,100-p)
    ck('correct_fixed_quarter_marginal_concentration',ci>=25 and pi>=25 and Q(ci,pi)>=Q(1,4))
# True balanced central exact countermodel absent dispersion: whole diagonal algebra permuted, all leakage zero.
D=9;G=np.roll(np.eye(D),1,axis=0);P=np.diag([1]*4+[0]*5);Y=G@P@G.T
ck('dispersion_indispensable_balanced_exact_center',hs(P@Y-Y@P)==0 and hs(Y-P)>0)
print(json.dumps({'status':'PASS','scope':'Independent exact weighted product-Haar dilation, true virtual center projection, corrected marginal selection; native asymptotic flux uses cited inputs.','counts':C,'total':sum(C.values()),'diagnostics':diag},indent=2,sort_keys=True))
