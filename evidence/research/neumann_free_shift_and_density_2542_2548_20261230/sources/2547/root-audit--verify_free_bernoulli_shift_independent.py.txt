import json
import numpy as np
rng=np.random.default_rng(20261230)
def need(p,label):
 if not bool(p):raise RuntimeError(label)
def adj(x):return x.conj().T
def unit(n):return np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
def tr(x):return np.trace(x)/len(x)
def vnorm(x):return np.linalg.norm(x)/np.sqrt(len(x))
c={"mixed_aperture_exact_fourier":0,"mixed_cauchy":0,"purity_gram":0,"rank_aperture_bound":0,"outside_tail_negative":0,"remote_trace_identity":0,"half_projector_exact":0}
maxerr=0.
for n in (3,5,7,9,13):
 z=np.exp(2j*np.pi/n);X=np.roll(np.eye(n,dtype=complex),1,axis=0);Z=np.diag(z**np.arange(n))
 ds=[(i,j) for i in range(n) for j in range(n)]
 def W(v):
  p,q=map(int,v);return np.exp(1j*np.pi*p*q/n)*np.linalg.matrix_power(X,p)@np.linalg.matrix_power(Z,q)
 ws=np.array([W(d) for d in ds]);flat=ws.reshape(n*n,-1)/np.sqrt(n)
 phi=np.array([sum(np.exp(-np.pi*((a+n*i)**2+(b+n*j)**2)/(2*n)) for i in range(-4,5) for j in range(-4,5)) for a,b in ds])
 chi=np.array([[z**(p*v-q*u) for p,q in ds] for u,v in ds]) # possible overall reflected Fourier sign, phi is even
 coef=(chi.conj()@phi/n**2).real
 need(coef.min()>-1e-12,"Gaussian positive Fourier")
 def overlaps(A,B):
  mats=A@ws@adj(B);return flat.conj()@mats.reshape(n*n,-1).T/np.sqrt(n)
 def S(A,B):
  mat=overlaps(A,B);return float(np.sum(phi[:,None]*phi[None,:]*abs(mat)**2)/n)
 for _ in range(25):
  A,B,T=unit(n),unit(n),unit(n)
  lhs=S(A,B);la=overlaps(A,A)*n;lb=overlaps(B,B)*n
  rhs=np.sum(coef[:,None]*coef[None,:]*la*lb.conj())/n
  maxerr=max(maxerr,float(abs(lhs-rhs)))
  need(abs(lhs-rhs)<2e-10,"mixed Fourier equality");c["mixed_aperture_exact_fourier"]+=1
  need(lhs<=np.sqrt(S(A,A)*S(B,B))+1e-10,"CS");c["mixed_cauchy"]+=1
  bidx=rng.integers(0,n*n,9);cidx=rng.integers(0,n*n,8)
  p=rng.random(9);p/=p.sum();q=rng.random(8);q/=q.sum()
  ys=np.array([(A@ws[i]@adj(A)@B@ws[j]@adj(B)@T).ravel()/np.sqrt(n) for i in bidx for j in cidx])
  gram=ys.conj()@ys.T;weights=(p[:,None]*q[None,:]).ravel()
  rho=ys.T@(weights[:,None]*ys.conj())
  diff=0.
  ix=[(int(i),int(j)) for i in bidx for j in cidx];R=adj(B)@A
  for (i,j),(i2,j2),g in zip(ix*len(ix),[a for a in ix for _ in ix],gram.T.ravel()):
   # rows and columns interchange harmlessly under squared modulus and reversed differences
   db=np.subtract(ds[i2],ds[i]);dc=np.subtract(ds[j2],ds[j])
   h=tr(W(dc)@R@W(db)@adj(R))
   diff=max(diff,abs(abs(g)**2-abs(h)**2))
  need(diff<2e-11,"Gram difference");c["purity_gram"]+=1
  r=min(n*n,n+2);proj=flat[:r].conj()@rho@flat[:r].T
  need(np.trace(proj).real<=np.sqrt(r*np.trace(rho@rho).real)+1e-10,"rank purity");c["rank_aperture_bound"]+=1
  Y=ys.copy();Y[0]=(A@ws[bidx[0]]@adj(A)@B@ws[cidx[0]]@adj(B)@unit(n)).ravel()/np.sqrt(n)
  if np.max(abs(abs(Y.conj()@Y.T)**2-abs(gram)**2))>1e-4:c["outside_tail_negative"]+=1
  V=unit(n);H=unit(n);H=H@np.diag([1 if i%2 else -1 for i in range(n)])@adj(H);j=int(rng.integers(-9,10));k=int(rng.choice([-3,-2,-1,1,2,3]));Vj=np.linalg.matrix_power(V,j);Vk=np.linalg.matrix_power(V,k);Dj=Vj@H@adj(Vj);Djk=Vk@Dj@adj(Vk);E=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
  need(abs(tr(E@Vk)-tr(Dj@E@Djk@Vk))<2e-11,"remote exact identity");c["remote_trace_identity"]+=1
  P=(H+np.eye(n))/2;Q=(Dj+np.eye(n))/2;A0=2*P-np.eye(n);B0=2*Q-np.eye(n);C=(A0@B0+B0@A0)/2
  need(vnorm(A0@C-C@A0)<1e-11 and vnorm(P@C@P-(2*P@Q@P-P))<1e-11,"projector identity");c["half_projector_exact"]+=1
need(c["outside_tail_negative"]==125,"tail dependence adverse")
print(json.dumps({"result":"PASS","source_sha256":"ab222a076cecfe282120334c1c44cd0ed246901a3367a308ffa1d062f97e7843","max_mixed_fourier_error":maxerr,"controls":c},indent=2,sort_keys=True))
