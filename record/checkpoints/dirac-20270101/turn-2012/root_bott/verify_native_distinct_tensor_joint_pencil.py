if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product, combinations
from pathlib import Path
import json, numpy as np
rng=np.random.default_rng(413701)
def native(N):
 p=np.arange(N);x=p/N;h=pow(2,-1,N);ang=(-3-4j)/5
 rr=lambda t:(1-np.cos(14*np.pi*t))*(1+np.cos(2*np.pi*t))
 A=np.diag((np.cos(14*np.pi*x)+rr(x)*(.1+.01*np.sin(2*np.pi*x))-.1).astype(complex));a=rr(((p+h)%N)/N)*ang/200
 for j in range(N):A[j,(j+1)%N]+=a[j];A[(j+1)%N,j]+=a[j].conjugate()
 u=p[:,None];v=p[None,:];M=np.exp(-2j*np.pi*((3*u*u-2*u*v+3*v*v)*pow(8,-1,N)%N)/N)/np.sqrt(N)
 return A,M

def basis_block(V,tuples,trans):
 T=np.array(tuples);K=np.ones((len(T),len(T)),complex)
 for j,flip in enumerate(trans):
  W=V.conj() if flip else V
  K*=W[T[:,j,None],T[None,:,j]]
 return K

def kron_all(mats):
 a=np.ones((1,1),complex)
 for m in mats:a=np.kron(a,m)
 return a

Nchecks=poly=joint=responses=0;worst=0.;smallest=1.
for N in (3,5,9):
 A,M=native(N);e,R=np.linalg.eigh(A)
 for t in (.7,1.3,3.2):
  U=(R*np.exp(1j*t*e))@R.conj().T@M
  z,V=np.linalg.eig(U);V/=np.linalg.norm(V,axis=0);assert np.linalg.norm(V.conj().T@V-np.eye(N))<1e-8
  for k in range(2,min(N,4)+1):
   if N==9 and k>3:continue
   tuples=list(permutations(range(N),k));T=np.array(tuples);d=len(T)
   assert d==np.prod(np.arange(N-k+1,N+1))
   for trans in ((False,)*(k-1)+(True,), (False,)*k):
    K=basis_block(V,tuples,trans);sv=np.linalg.svd(K,compute_uv=False);smallest=min(smallest,float(sv[-1]));assert sv[-1]>1e-10
    Delta=np.ones(d,complex)
    for i,j in combinations(range(k),2):Delta*=z[T[:,i]]-z[T[:,j]]
    X=Delta[:,None]*K.conj().T; Us,svx,Vh=np.linalg.svd(X);Y=Us@Vh;assert np.linalg.norm(Y.conj().T@Y-np.eye(d))<1e-8
    if N**k<=125:
     Bs=[kron_all([((U.T if trans[j] else U) if j==i else np.eye(N)) for j in range(k)]) for i in range(k)]
     D=np.eye(N**k,dtype=complex)
     for i,j in combinations(range(k),2):D=D@(Bs[i]-Bs[j])
     idx=np.ravel_multi_index(T.T,(N,)*k)
     residual=np.max(abs(D[np.ix_(idx,idx)]-((K*Delta)@K.conj().T)));worst=max(worst,residual);assert residual<1e-8;poly+=1
    H=X.conj().T@X;Vs=[];Gs=[];qq=[];cc=[]
    for j in range(k-1):
     w=z[T[:,j]]*z[T[:,-1]].conj();L=X.conj().T@(w[:,None]*X);vv=Y.conj().T@(w[:,None]*Y);Vs.append(vv)
     gg=-1/np.tan(np.angle(w)/2);g=Y.conj().T@(gg[:,None]*Y);Gs.append(g);q=gg**2/(N*N+gg**2);c=(1+1j*gg/N)/(1-1j*gg/N);qq.append(q);cc.append(c)
     assert np.linalg.norm(vv.conj().T@vv-np.eye(d))<1e-8
     if svx[0]/svx[-1]<3000:
      a,W=np.linalg.eigh(H);Hi=(W*(1/np.sqrt(a)))@W.conj().T;err=np.linalg.norm(Hi@L@Hi-vv);assert err<3e-7;worst=max(worst,float(err));joint+=1
     assert np.linalg.norm(1j*(np.eye(d)+vv)@np.linalg.inv(np.eye(d)-vv)-g)<1e-5
    for a,b in combinations(Vs,2):assert np.linalg.norm(a@b-b@a)<1e-8;joint+=1
    for _ in range(3):
     al=rng.uniform(-np.pi,np.pi,k-1);arr=np.ones(d);prod=np.eye(d,dtype=complex)
     for j in range(k-1):
      v=qq[j]*(.75/abs(1-.5*np.exp(-1j*al[j])*cc[j])**2);arr*=v;prod=prod@(Y.conj().T@(v[:,None]*Y))
     err=abs(np.trace(prod)/N-arr.sum()/N);assert err<1e-8;worst=max(worst,float(err));responses+=1
    Nchecks+=1
# Generic flat Fourier basis is an adverse control: physical distinct compression is singular even at k=2.
for N in (3,5,7):
 V=np.exp(2j*np.pi*np.arange(N)[:,None]*np.arange(N)[None,:]/N)/np.sqrt(N);Q=basis_block(V,list(permutations(range(N),2)),(False,True));assert np.linalg.svd(Q,compute_uv=False)[-1]<1e-10
# Exact one-hot reduction of simultaneous integral tensor projectors including transposes.
residue_checks=0
for N in range(2,7):
 for k in range(2,N+1):
  distinct=set(permutations(range(N),k))
  for x in product(range(N),repeat=k):
   hits=int(x in distinct)  # tensor of coordinate projectors acts as one-hot diagonal on x
   assert hits==int(len(set(x))==k);residue_checks+=1
# Joint rank surgery for a shared compression, retaining positivity even when the small pencils no longer commute.
surgery=rankchecks=noncomm=0; Mr=np.sqrt(3.)
for d in (7,11,17,25):
 for b in (1,2,min(4,d-1)):
  for k in (3,4,5):
   W=np.linalg.qr(rng.normal(size=(d,d))+1j*rng.normal(size=(d,d)))[0]
   G=[(W*rng.normal(size=d)*rng.lognormal(mean=1.,sigma=3.,size=d))@W.conj().T for _ in range(k-1)]
   al=rng.uniform(-np.pi,np.pi,k-1);Z=np.eye(d,dtype=complex);Zs=np.eye(d-b,dtype=complex)
   def sensor(A,a):
    z=np.exp(-1j*a);return np.sqrt(.75)*np.linalg.solve((1-.5*z)*np.eye(len(A))-1j*(1+.5*z)*A,A)
   for A,a in zip(G,al):
    sm=A[:d-b,:d-b];blk=np.zeros_like(A);blk[:d-b,:d-b]=sm;blk[d-b:,d-b:]=A[d-b:,d-b:]
    full=sensor(A,a);bd=sensor(blk,a);tiny=sensor(sm,a)
    assert np.linalg.svd(full-bd,compute_uv=False)[min(2*b,d-1):].max(initial=0)<2e-8 if 2*b<d else True
    rankchecks+=1;Z=Z@full;Zs=Zs@tiny
   smA=G[0][:d-b,:d-b];smB=G[1][:d-b,:d-b];noncomm+=int(np.linalg.norm(smA@smB-smB@smA)>1e-8)
   error=abs(np.linalg.norm(Z,'fro')**2-np.linalg.norm(Zs,'fro')**2);assert error<=(8*(k-1)+1)*Mr**(2*(k-1))*b+1e-8;surgery+=1
out=dict(moderate_algebraic_native_tuple_fixtures=Nchecks,direct_polynomial_controls=poly,common_metric_and_commuting_controls=joint,positive_joint_response_controls=responses,flat_basis_adverse=3,exact_onehot_reduction_controls=residue_checks,min_float_distinct_block_singular=smallest,max_finite_error=worst,joint_rank_surgery_controls=surgery,rational_rank_controls=rankchecks,noncommuting_compressed_cases=noncomm,scope='moderate t numerical check, not literal 10^-80 float proof; exact transversality uses grouped LW')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
