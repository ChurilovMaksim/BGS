"""Independent finite Weyl one-design and reducible SU stress for f97e3516; not an asymptotic gap simulation."""
import hashlib,json,math,os
from pathlib import Path
from collections import Counter
import numpy as np
from itertools import product
from scipy.linalg import block_diag,expm
from fractions import Fraction as F
root=Path(__file__).resolve().parents[2]
src=root/'paired_rank_jan1/uniform_cartan_lie_stability_and_native_simple_A.md';pin='f97e3516acf008fea622b7ea9735f85452906458597ffa604d70a612fdae6cb1'
if hashlib.sha256(src.read_bytes()).hexdigest()!=pin:raise RuntimeError('source pin')
if hashlib.sha256((root/'paired_rank_jan1/native_all_lie_normalizer_escape.md').read_bytes()).hexdigest()!='e70ce84cd030f7445dd36c3ac4bf6ce82d08e00c7800f77d8009c65139508f62':raise RuntimeError('law pin')
C=Counter();rng=np.random.default_rng(55027713)
def ck(k,t):
    if not t:raise ArithmeticError(k)
    C[k]+=1
def near(k,a,b):ck(k,abs(a-b)<2e-8*(1+abs(a)+abs(b)))
def unit(d):
    z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def hs(x):return np.vdot(x,x).real/x.shape[0]
def basis(d):
    h=[]
    for i in range(d):
      for j in range(i):
        x=np.zeros((d,d),complex);x[i,j]=x[j,i]=np.sqrt(d/2);h.append(x)
        x=np.zeros((d,d),complex);x[i,j]=1j*np.sqrt(d/2);x[j,i]=-x[i,j];h.append(x)
    for i in range(1,d):
        v=np.zeros(d);v[:i]=1;v[i]=-i;h.append(np.diag(v*np.sqrt(d/(i*(i+1)))))
    return np.array(h)
def transform(t,F):return np.einsum('ia,jb,ijc->abc',t,t,F,optimize=True)
def image(t,F):return np.einsum('ci,abi->abc',t,F,optimize=True)
def ldef(t,L):return np.linalg.norm(image(t,L)-transform(t,L))**2/t.shape[0]**2
def co(E,V):return np.array([[(np.vdot(a,b)/len(a)).real for b in V] for a in E])
L3=E3=None
for d in (2,3,4,5):
    r=d*d-1;E=basis(d);I=np.eye(d);B=np.concatenate([[I],E]);basisM=np.array([v.ravel()/np.sqrt(d) for v in B]).T
    near('complex_HS_basis',np.linalg.norm(basisM.conj().T@basisM-np.eye(d*d)),0)
    L=np.empty((r,r,r));J=L.copy()
    for a,b in product(range(r),repeat=2):
        x=E[a];y=E[b];comm=1j*(x@y-y@x);jord=(x@y+y@x)/2-I*np.trace(x@y)/d
        L[a,b]=[(np.vdot(z,comm)/d).real for z in E];J[a,b]=[(np.vdot(z,jord)/d).real for z in E]
    cj=float(F(r-3,2*r));cl=float(F(2*(r+1),r));near('exact_J_covariance_constant',np.linalg.norm(J)**2/r**2,cj);near('exact_L_covariance_constant',np.linalg.norm(L)**2/r**2,cl)
    for label,M,cm in (('J',J,cj),('L',L,cl)):
        near(label+'_actual_scalar_covariance',np.linalg.norm(M.reshape(r*r,r).T@M.reshape(r*r,r)/r**2-cm*np.eye(r)/r),0)
    trE=co(E,np.transpose(E,(0,2,1)));v=unit(d);ad=co(E,[v@x@v.conj().T for x in E])
    zx=np.diag(np.exp(2j*np.pi*np.arange(d)/d));xx=np.roll(I,1,axis=0)
    U=[np.linalg.matrix_power(xx,a)@np.linalg.matrix_power(zx,b) for a,b in product(range(d),repeat=2)]
    if d==2:
        near('d2_cubic_vanishes',cj,0)
        continue
    if d==3:E3,L3=E,L
    k=rng.normal(size=(r,r));sk=k-k.T;tnear=expm(.035*sk)@ad
    o=np.linalg.qr(rng.normal(size=(r,r)))[0]
    for name,t in [('inner',ad),('outer',-ad@trE),('mixed',tnear),('reflected',-tnear@trE),('random',o),('negid',-np.eye(r))]:
        e=ldef(t,L)
        jt=image(t.T,transform(t,J));c=(jt*J).sum()/r**2/cj;s=1 if c>=0 else -1
        je=np.linalg.norm(jt-s*J)**2/r**2
        ck('sign_polarized_jordan',je<=(15*math.pi**2/2)*e+1e-10)
        if name in ('inner','outer'):near('true_Lie_automorphism_zero',e,0);ck('outer_Jordan_sign',s==(1 if name=='inner' else -1))
        te=t if s==1 else -t@trE
        SS=basisM@block_diag(np.ones((1,1)),te)@basisM.conj().T; phi=lambda X:(SS@X.ravel()).reshape(d,d)
        approx=I*0j
        su=[phi(u) for u in U];mm=0;mf=0
        for a,u in enumerate(U):
            sup=su[a]
            approx+=sup.conj().T@sup/len(U)
            ul=SS@np.kron(u,I)@SS.conj().T
            left=np.einsum('ijkj->ik',ul.reshape(d,d,d,d))/d
            mf+=hs(ul-np.kron(left,I))/len(U)
            for b,w in enumerate(U):mm+=hs(phi(u@w)-sup@su[b])/(len(U)**2)
        near('second_moment_not_pointwise',np.linalg.norm(approx-I),0)
        sv=np.linalg.svd(SS.reshape(d,d,d,d).transpose(0,2,1,3).reshape(d*d,d*d),compute_uv=False)/d
        near('exact_left_algebra_leakage',mf,1-sum(sv**4));ck('rank_one_bounds_leakage',1-sv[0]**2<=mf+1e-9 and mf<=mm+1e-9)
        near('exact_Lie_Jordan_Haar_composite',mm,(r/d**2)**2*(je+e/4))
    # Bad use of the one direction I: S(X)=2 tr(X) I-X is unital, physically very different from conjugation.
    rr=lambda x:2*np.trace(x)/d*I-x
    near('one_point_unital_not_global_phase',np.linalg.norm(rr(I)-I),0)
    mean=np.mean([hs(rr(u@w)-rr(u)@rr(w)) for u in U for w in U])
    ck('two_Haar_product_detects_phase',mean>1)
# Reducible physical embeddings, including giant/trivial and missing dual constituents.
for a,b,c in ((3,1,1),(0,3,2),(4,0,1),(1,2,8),(2,2,1)):
    typ=[1]*a+[-1]*b+[0]*c;dims=[3 if s else 1 for s in typ];cuts=np.cumsum([0]+dims);D=sum(dims)
    r=8;rho=lambda x:block_diag(*[(x if s==1 else -x.T) if s else np.zeros((1,1)) for s in typ]);Rho=[rho(x) for x in E3]
    cas=sum(z@z for z in Rho)/r;kap=(np.trace(cas)/D).real;K=np.max(np.linalg.eigvalsh(cas))
    near('reducible_casimir_vs_kappa',kap,3*(a+b)/D);near('reducible_second_bound',K,1)
    for g in (unit(D),np.eye(D,dtype=complex)):
        T0=np.array([[(np.vdot(x,g@y@g.conj().T)/D/kap).real for y in Rho] for x in Rho])
        uu,ss,vh=np.linalg.svd(T0);T=uu@vh;z=1-np.sum(ss**2)/r
        pe=np.mean([hs(g@Rho[j]@g.conj().T-sum(T[i,j]*Rho[i] for i in range(r))) for j in range(r)])
        near('polar_compression_identity',pe,kap*(z+sum((1-ss)**2)/r))
        ck('actual_compressed_bracket_not_globally_unitary',ldef(T,L3)<=(14+48*K)*z+1e-9)
        for out in (False,True):
           trans=lambda s: -s if out else s
           H=np.zeros_like(g)
           for i,s in enumerate(typ):
             for j,t in enumerate(typ):
                if s!=trans(t):continue
                ii=slice(cuts[i],cuts[i+1]);jj=slice(cuts[j],cuts[j+1]);bl=g[ii,jj];H[ii,jj]=np.trace(bl)/len(bl)*np.eye(len(bl))
           h=unit(3);h*=np.exp(-1j*np.angle(np.linalg.det(h))/3)
           act=lambda v:block_diag(*[(v if s==1 else v.conj()) if s else np.ones((1,1)) for s in typ])
           near('intertwines_on_actual_reducible_blocks',np.linalg.norm(H@act(h)-act(h.conj() if out else h)@H),0)
           if out and a!=b:ck('no_global_unitary_intertwiner',np.linalg.matrix_rank(H,tol=1e-9)<D)
           for mask in range(8):
               S=[s for j,s in enumerate((-1,0,1)) if (mask>>j)&1]
               Q=np.diag(np.repeat([int(t in S) for t in typ],dims));V=np.diag(np.repeat([int(trans(t) in S) for t in typ],dims))
               near('exact_type_transport_including_absence',np.linalg.norm(H@Q-V@H),0)
               ck('physical_type_transport_bound',hs(g@Q@g.conj().T-V)<=4*hs(g-H)+1e-9)
# Traceless group logarithm, not a U(d) logarithm up to central scalar.
for d in range(3,29):
    for j in (1,max(1,(d-1)//2),-1):
        a=np.full(d,2*np.pi*j/d)
        a+=np.linspace(-.001,.001,d);a=(a+np.pi)%(2*np.pi)-np.pi
        k=round(sum(a)/(2*np.pi));b=a.copy()
        if k>0:b[np.argsort(a)[-k:]]-=2*np.pi
        if k<0:b[np.argsort(a)[:-k]]+=2*np.pi
        near('honest_traceless_log',np.sum(b),0);near('same_group_element_not_central_twist',np.max(np.abs(np.exp(1j*a)-np.exp(1j*b))),0)
        ck('log_uniform_op',np.max(np.abs(b))<=3*np.pi)
# Exact Weyl dimension lower comparisons in finite ranks.
for d in range(3,25):
   for j in range(1,d):
     for t in (1,2,3):
       # rectangular highest weight t omega_j
       dc=math.prod(F(t+b-a,b-a) for a in range(j) for b in range(j,d))
       ck('rectangular_hook_and_binomial',dc.denominator==1 and dc>=math.comb(d,j))
print(json.dumps({'pinned':pin,'controls':dict(sorted(C.items())),'total':sum(C.values()),'scope':'independent midpoint contractions, finite Haar-one-design superoperators, nonisotypic compression and representation algebra; not a native asymptotic simulation'},sort_keys=True))
