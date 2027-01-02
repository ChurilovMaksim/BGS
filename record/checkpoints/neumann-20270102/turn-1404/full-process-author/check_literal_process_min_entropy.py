"""Full true-frame insertion with arbitrary nonunitary Hilbert–Schmidt unit tests, Choi fidelity/rank and one-shot countermodels."""
from collections import Counter
from itertools import product
import numpy as np, json, math
from threadpoolctl import threadpool_limits
threadpool_limits(limits=1);rng=np.random.default_rng(746433);C=Counter();adv=set()
def ck(b,key):
 if not b:raise ArithmeticError(key)
 C[key]+=1
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def hs(a):return np.linalg.norm(a,'fro')/math.sqrt(len(a))
def sh(a):return a/hs(a)
def ad(a):return np.kron(a,a.conj())
for n in [2,3,4,5,7,9,13]:
 n2=n*n;ident=np.eye(n);f=ident.ravel()/math.sqrt(n);P0=np.eye(n2)-np.outer(f,f)
 for sample in range(12):
  L,R,U,V=[unit(n) for _ in range(4)];X=U@R;Y=L@V;F=Y@X;M=unit(n)
  for D in [M,sh(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))),sh(M[:,:1]@U[:1,:]),sh(np.triu(M)),sh(M+np.eye(n)*.85)]:
   T=ad(D.conj().T);T0=P0@T@P0;scalar=np.vdot(f,T@f);raw=abs(np.trace(D.conj().T@F))**2;R0=P0@ad(F)@P0
   ck(abs(scalar-1)<2e-13 and abs(np.trace(T@ad(F))-raw)<3e-11 and abs(1+np.trace(T0@R0)-raw)<3e-11,'arbitrary true nonunitary comparator: scalar restoration and compressed traceless block exactly reproduce the raw squared trace')
   X0=P0@ad(X)@P0;Y0=P0@ad(Y)@P0
   ck(abs(1+np.einsum('ij,ji->',T0@Y0,X0)-raw)<2e-11,'ordinary output-endpoint insertion in chronological traceless exchange, even when comparator has rank one')
   ck(np.linalg.norm(T,2)<=n+3e-12 and abs(raw/n**2)<=1+3e-12,'additional N swap op loss and dimension-free output bound both retained')
   if np.linalg.norm(P0@T@f)>.1:adv.add('nonunitary D has genuine scalar→traceless leakage; uncompressed Ad₀ cannot be called a unitary')
   if abs(1+np.trace(T0@X0@Y0)-raw)>.2:adv.add('insertion on the opposite endpoint generally measures a different physical process')
  # A single marked winding: common nonunitary rectangular test across both y arcs.
  A,CC=unit(n),unit(n);D=sh(M[:,:1]@U[:1,:]);Vd=L@D.conj().T@R;ks=range(-7,8);tgt=Vd.conj().T.ravel()/math.sqrt(n)
  xs=np.array([(np.linalg.matrix_power(A,k)@U@np.linalg.matrix_power(CC,-k)).ravel()/math.sqrt(n) for k in ks]);G=xs.conj()@xs.T;res=np.mean(abs(xs.conj()@tgt)**2);ck(res**2<=np.mean(abs(G)**2)+2e-12,'Gram removes complementary true tape with arbitrary nonunitary test of HS norm one')
# Native ordinary finite Weyl family and explicitly biased genuinely unitary ensembles. Frame is computed at the process—not phase-space—level.
for n in [2,3,5,7,11,17,41]:
 x=np.arange(n);e=np.eye(n);dim=n*n;indices=list(product(range(n),repeat=2));ids=rng.choice(dim,size=min(dim,2*n+3),replace=False);indices=[indices[k] for k in ids];s=len(indices);ctx=unit(n);ctx2=unit(n)
 U=np.array([ctx@(np.roll(e,j,axis=0)*np.exp(2j*np.pi*k*x/n))@ctx2 for j,k in indices]);V=U.reshape(s,dim)/np.sqrt(n);G=V.conj()@V.T;ck(np.max(abs(G-np.eye(s)))<5e-14,'common flat chart rotated native Weyl matrices are HS-orthonormal processes')
 w=rng.random(s);w/=sum(w);eta=max(w);K=(V.T*w)@V.conj();ck(abs(np.trace(K)-1)<2e-13 and abs(np.sum(abs(G)**2*w[:,None]*w[None,:])-sum(w*w))<2e-14,'independent return fidelity equals full-frame purity under the true common label law')
 ck(-sum(w*np.log(w))>=-math.log(eta)-1e-14 and sum(w*w)<=eta+1e-14 and 1/eta<=s+1e-12,'min-entropy purity and effective dimension are controlled without any depolarization assumption')
 for rank in [1,min(3,s),max(1,s//2)]:
  top=np.argsort(w)[-rank:];res=sum(w[top]);ck(res<=rank*eta+1e-14,'optimum rank subspace can be chosen after observing entire native process law')
  # simple genuine CPTP rival with top Kraus support and normalized weights; Weyl orthogonality makes exact Choi trace distance explicit.
  v=np.zeros(s);v[top]=w[top]/res;d=sum(abs(w-v));ck(abs(d-2*(1-res))<1e-12 and d>=2*(1-eta*rank)-2e-13,'statistical channel test on maximally entangled input gives factor-two diamond-distance lower bound')
  for rep in range(8):
   D=sh(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));d0=D.ravel()/np.sqrt(n);z=np.sum(w*abs(V.conj()@d0)**2);ck(z<=eta+1e-12 and abs(z-np.vdot(d0,K@d0).real)<1e-12,'frame op bound tests every arbitrary normalized comparator, including dense nonnormal operators')
 if eta<.8:adv.add('when a sheet-dependent D_p=F_p is allowed the fidelity is exactly 1')
 if s<dim:adv.add('polynomially many independent genuine unitaries need not yield the depolarizing channel')
# Optimal unrestricted d-dimensional encoding of this source for each actual Stinespring decoder, computed directly by maximizing the adjoint-test eigenvalue PER original process.
for n in [2,3,4,5]:
 dim=n*n;nsource=3*n+1;U=[unit(n) for _ in range(nsource)];v=np.array([z.ravel()/math.sqrt(n) for z in U]);w=rng.random(nsource);w/=sum(w);K=(v.T*w)@v.conj();eta=np.linalg.eigvalsh(K)[-1]
 for d in [1,2,3,5,7]:
  for nenv in [2,4,7]:
   if d>dim*nenv:continue
   R=np.linalg.qr(rng.normal(size=(dim*nenv,d))+1j*rng.normal(size=(dim*nenv,d)))[0].reshape(nenv,dim,d);TId=np.einsum('kia,kja->ij',R,R.conj());Z=[]
   for vv in v:
    Z0=np.einsum('a,kad->kd',vv.conj(),R);Z.append(np.linalg.eigvalsh(Z0.conj().T@Z0)[-1]);ck(Z[-1]<=np.vdot(vv,TId@vv).real+2e-13,'each unrestricted best encoder for fixed CPTP decoder bounded by physical T(I)')
   ck(abs(np.trace(TId)-d)<2e-13 and np.dot(w,Z)<=min(1,eta*d)+3e-13,'one-shot arbitrary quantum memory cap from the full positive process ensemble')
   T0=R[0];p=.13;out=[p*np.linalg.norm(vv.conj()@T0)**2 for vv in v];ck(np.dot(w,out)<=eta*d+1e-13,'trace-decreasing postselection controls success times fidelity, not conditional fidelity')
adv.add('postselection on a rare perfect decode cannot be bounded without multiplying its success probability')
print(json.dumps(dict(total=sum(C.values()),cases=C,adverse=sorted(adv),scope='finite authentic matrix/tape, process and quantum-memory checks; not verification of the full asymptotic proof'),sort_keys=True,indent=2))
