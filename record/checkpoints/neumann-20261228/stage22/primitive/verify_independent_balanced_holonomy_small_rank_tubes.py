"""Finite arbitrary projection pairs, marginal trimming, positive matrix Fejer and coarea checks."""
if not __debug__:raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
from fractions import Fraction as F
from collections import Counter
from itertools import product,combinations
import json
import numpy as np
rng=np.random.default_rng(625);C=Counter()
def ck(v,s):
    if not v:raise RuntimeError(s)
    C[s]+=1
def cg(m,n):return rng.normal(size=(m,n))+1j*rng.normal(size=(m,n))
def unit(n):return np.linalg.qr(cg(n,n))[0]
def op(x):return np.linalg.norm(x,2)
def herm(x):return (x+x.conj().T)/2
def sqr(x):
    v,U=np.linalg.eigh(herm(x));return (U*np.sqrt(np.maximum(v,0))[None,:])@U.conj().T
def tr1(P,n):return np.einsum('acad->cd',P.reshape(n,n,n,n))
def tr2(P,n):return np.einsum('abcb->ac',P.reshape(n,n,n,n))
def W(n,a,b):
    x=np.arange(n);A=np.zeros((n,n),complex);A[x,(x+b)%n]=np.exp(2j*np.pi*a*(x+b/2)/n);return A
for n in (3,5,7):
  # Exact ordinary Gaussian coherent frame, including all translated unitary
  # support; structural output uses nonlinear periodic fixture only to test
  # matrix measure algebra, not to simulate the native Gibbs law.
  x=np.arange(n);psi=np.exp(-np.pi*np.minimum(x,n-x)**2/n).astype(complex);psi/=np.linalg.norm(psi)
  frame=[W(n,a,b)@psi for a,b in product(range(n),repeat=2)]
  atoms=[np.outer(v,v.conj())/n for v in frame];ck(op(sum(atoms)-np.eye(n))<1e-12,'actual_discrete_positive_gaussian_frame_resolution')
  xy=np.array(list(product(np.arange(n)/n,np.arange(n)/n)))
  z=xy+.07*np.sin(2*np.pi*xy[:,::-1])
  for d in (1,2,min(5,n*n)):
    J=np.linalg.qr(cg(n*n,d))[0];K=np.linalg.qr(cg(n*n,d))[0];P=J@J.conj().T/d
    A=unit(n);T=np.kron(A,A);s=np.linalg.svd(K.conj().T@T@J,compute_uv=False)
    U,sv,Vh=np.linalg.svd(K.conj().T@T@J);correct=Vh.conj().T@U.conj().T
    ck(np.linalg.norm(T@J@correct-K)**2<=2*(d-sum(s*s))+1e-12,'arbitrary_source_target_purification_matching')
    rho=[tr2(P,n),tr1(P,n)];G=[];tail=0.
    for r in rho:
        lam,V=np.linalg.eigh(herm(r));cut=lam<=2/n;G.append((V*cut[None,:])@V.conj().T)
        excess=np.sum(np.abs(lam-1/n));tail+=2*excess
        ck(sum(lam[~cut])<=2*excess+1e-13,'one_body_upper_eigenvalue_cut_price')
    GG=np.kron(*G);Q=GG@P@GG
    ck(np.trace(P-Q).real<=tail+1e-12,'joint_positive_marginal_discarded_mass')
    ck(max(op(tr1(Q,n)),op(tr2(Q,n)))<=2/n+2e-13,'trimmed_both_marginals_bounded_without_rank_loss')
    if n==7:continue # keep exact matrix-measure replay inexpensive
    M=[];pos=[]
    for i,j in product(range(n*n),repeat=2):
        A=J.conj().T@GG@np.kron(atoms[i],atoms[j])@GG@J;M.append(herm(A));pos.append((z[i]+z[j])%1)
    M=np.array(M);pos=np.array(pos);trM=np.trace(M,axis1=1,axis2=2).real
    ck(np.min(np.linalg.eigvalsh(M))>=-2e-14 and op(M.sum(axis=0))<=1+2e-13,'matrix_measure_positive_and_mass_at_most_identity')
    S=2;Kidx=list(product(range(-S,S+1),repeat=2))
    w=np.array([(S+1-abs(a))*(S+1-abs(b))/(S+1)**4 for a,b in Kidx])
    V=np.exp(2j*np.pi*np.array(Kidx)@pos.T)
    Fhat=np.einsum('kj,jab->kab',V,M);lhs=sum(ww*np.linalg.norm(A)**2/d for ww,A in zip(w,Fhat))
    # PSD matrix product trace can be evaluated directly on all atoms.
    Gf=np.real(np.einsum('kab,lba->kl',M,M))
    ck(np.min(Gf)>=-5e-14,'trace_product_positive_without_commuting_atoms')
    T=np.zeros((len(M),len(M)))
    for i in range(2):
      delta=pos[:,i,None]-pos[None,:,i];Fj=abs(sum(np.exp(2j*np.pi*j*delta) for j in range(S+1))/(S+1))**2
      T=Fj if i==0 else T*Fj
    rhs=np.sum(T*Gf)/d;ck(abs(lhs-rhs)<3e-13,'exact_positive_matrix_fejer_trace_identity')
    for r in (.05,.2,.4):
        delta=np.abs((pos[:,None,:]-pos[None,:,:]+.5)%1-.5).max(axis=2);near=delta<=r
        cap=max(near@trM)
        ck(np.sum(T*Gf*near)/d<=cap*np.sum(trM)/d+3e-13,'near_tube_trace_cap_pays_rank_once')
        ck(np.sum(T*Gf*(~near))/d<=max((T[~near].max() if (~near).any() else 0),0)*np.linalg.norm(M.sum(axis=0))**2/d+3e-13,'far_kernel_normalized_total_square_mass_no_rank')
# Coarea small-set lemma in true finite bistochastic kernels. Mix uniform
# with arbitrary permutation mass; choose D≤n/4 and eta=.3.
for n in (12,17,31):
    D=n//4;eta=.3;P=.7*np.ones((n,n))/n+.3*np.eye(n)[rng.permutation(n)]
    for h in range(D+1):
     for k in range(D+1):
        a=rng.choice(n,h,replace=False);b=rng.choice(n,k,replace=False);flow=sum(P[i,j] for i in a for j in b)
        ck(flow<=min(h,k,(1-eta)*max(h,k))+1e-12,'variable_small_rank_flow_enlargement')
        ck(h+k-2*flow>=eta*(h+k)/2-1e-12,'coarea_crossing_lower')
    for _ in range(40):
      u=np.sort(rng.random(n)**3)[::-1];v=np.sort(rng.random(n)**3)[::-1];u/=np.linalg.norm(u);v/=np.linalg.norm(v)
      t=1/np.sqrt(D+1);x=np.maximum(u-t,0);y=np.maximum(v-t,0);H=sum(x*x)+sum(y*y)
      A=np.sum(P*np.abs(x[:,None]**2-y[None,:]**2));E=np.sum(P*(u[:,None]-v[None,:])**2)
      ck(eta*H/2<=A+1e-13 and A<=np.sqrt(E*2*H)+1e-13,'small_rank_coarea_and_energy_bound')
      for k in (1,D):
         ck(sum(u[:k]**2)<=16*E/eta**2+2*k/(D+1)+1e-12,'general_top_Schmidt_mass_budget')
# Exact literal first-order margins with all complex orientations.
import decimal
from decimal import Decimal as D
decimal.getcontext().prec=100
tau=D('1e-80');pi0=D('3.1415926535897932384626433832795028841971693993751');r2=D(2).sqrt()
m=tau*pi0/(200*r2);err=D('1e-129')
ck(m-err>tau/100 and (D(441)/10)*pi0/r2*tau+err<110*tau,'exact_literal_peak_and_anchor_amplitude_margins')
ck(F(36,25)>1 and F(64,25)>1,'phase_ratio_distance_from_both_signs')
B=np.array([[3,2],[4,3]]);a=np.array([7,0]);b=np.array([0,1]);c=B@b
ck(np.all(a-3*c+9*b==np.array([1,0])),'three_actual_anchor_generator_relation')
ck(np.all((B-np.eye(2,dtype=int))@np.array([1,-1])==2*b),'actual_halfgrid_relation_for_quantitative_reflection')
for _ in range(900):
 t=rng.random(2);z=(3+4j)/5*float(m/tau);A0=98+0j;anchors={tuple(a):A0,tuple(B@a):A0,tuple(b):z,tuple(c):z,tuple(B@c):z}
 Dmax=max(abs(v-np.exp(2j*np.pi*np.dot(k,t))*v.conjugate()) for k,v in anchors.items())
 ck(Dmax>1/3000,'finite_uniform_reflection_margin_counterexample_search')
print(json.dumps({'scope':'Finite algebra and literal fixed first-response margins, not an actual high-rank gap','checks':C},sort_keys=True,indent=2))
