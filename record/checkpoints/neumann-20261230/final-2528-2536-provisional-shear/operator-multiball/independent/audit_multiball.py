"""Finite discrete ambiguity/Husimi, adaptive moving masks and quasistationary TV tests, independently derived."""
import numpy as np,json
from collections import Counter
import itertools
rng=np.random.default_rng(744109)
cnt=Counter();errors=Counter()
def unit(n):
 z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q@np.diag(np.diag(r)/np.abs(np.diag(r)))
def vec(n):return unit(n)[:,0]
def frame(n):
 x=np.arange(n);g=sum(np.exp(-np.pi*(x+j*n)**2/n) for j in range(-6,7));g/=np.linalg.norm(g);W=[]
 for a in range(n):
  for b in range(n):
   W.append(np.roll(np.eye(n,dtype=complex),a,axis=0)*np.exp(2j*np.pi*((b*x+a*b*pow(2,-1,n))%n)/n))
 return g,np.array(W)
def nu(s,v,W,n):
 a=W@v
 return np.einsum('ai,ij,aj->a',a.conj(),s,a).real.reshape(n,n)/n
def conv(x,y):return np.fft.ifft2(np.fft.fft2(x)*np.fft.fft2(y)).real
def rev(y):return np.roll(y[::-1,::-1],(1,1),axis=(0,1))
def pure(v):return np.outer(v,v.conj())
def ent(p):
 p=np.asarray(p);p=p[p>0];return -np.sum(p*np.log(p))
def binary(p):return ent([p,1-p])
def probs(rots,s):
 n=len(s);q=len(rots); arr=[]
 for lab in itertools.product(range(n),repeat=q):
  x=np.eye(n,dtype=complex)
  for R,i in zip(rots,lab):x=pure(R[:,i])@x
  arr.append(np.trace(x@s@x.conj().T).real)
 return np.array(arr)
for n in [5,7,9,13,17]:
 g,W=frame(n);kap=nu(pure(g),g,W,n); D=np.arange(n);U=unit(n)
 for rep in range(7):
  R=unit(n);w=rng.random(n);w/=sum(w);s=(R*w)@R.conj().T;P=vec(n)
  mu=nu(s,g,W,n);mup=nu(pure(P),g,W,n);v=nu(s,P,W,n)
  rr=conv(v,kap)-conv(mu,rev(mup));errors['convolution']=max(errors['convolution'],abs(rr).max());assert abs(rr).max()<2e-13
  cnt['true_ambiguity_convolution_labels']+=n*n
  cnt['unsmoothed_raw_not_Husimi_negative']+=int(abs(v-conv(mu,rev(mup))).max()>1e-10)
  mom=np.einsum('aij,ji->a',W,s);pk=np.einsum('i,aij,j->a',P.conj(),W,P)
  for a,b in itertools.product(range(n),repeat=2):
   # commutator of W(B,C) and W(a,b) has phase Ca−Bb
   chi=np.exp(-2j*np.pi*(D[None,:]*a-D[:,None]*b)/n)
   assert abs((chi*v).sum()-mom[a*n+b]*pk[a*n+b].conj())<3e-13;cnt['true_symplectic_character']+=1
  ss=[];ns=[];As=[];Mk=[];weights=[]
  for j in range(6):
   s=U@s@U.conj().T;P=vec(n);mu=nu(s,g,W,n);pp=nu(s,P,W,n)
   pos=np.unravel_index(pp.argmax(),pp.shape)
   mask=np.zeros((n,n));mask[pos]=1.;rad=1
   ball=np.minimum(D,n-D)[:,None]**2+np.minimum(D,n-D)[None,:]**2<=rad*rad
   enlarged=np.roll(ball,pos,axis=(0,1))
   options=[(mu*np.roll(enlarged,tuple(z),axis=(0,1))).sum() for z in itertools.product(range(n),repeat=2)]
   z=np.unravel_index(np.argmax(options),(n,n)); A=np.roll(enlarged,z,axis=(0,1))
   wt=kap[ball].sum();assert wt*(pp*mask).sum()<=max(options)+1e-13
   weights.append(wt*(pp*mask).sum()); ss.append(s);ns.append(mu);As.append(A);cnt['adaptive_moving_date_bounds']+=1
  bar=sum(ss)/len(ss);allmask=np.any(As,axis=0);assert np.mean(weights)<=nu(bar,g,W,n)[allmask].sum()+1e-13
  cnt['joint_union_before_mixed_density']=cnt['joint_union_before_mixed_density']+1
  # The trace defect is bounded by the two true endpoints, not a summation over all L dates.
  assert np.linalg.svd(U@bar@U.conj().T-bar,compute_uv=False).sum()<=2/len(ss)+2e-12
  if n<=7 and rep<4:
   base=unit(n);rots=[np.linalg.matrix_power(U,-j)@base for j in range(3)]
   p0=probs(rots,bar);p1=probs(rots,U@bar@U.conj().T);df=np.linalg.svd(U@bar@U.conj().T-bar,compute_uv=False).sum()/2
   assert abs(p0-p1).sum()/2<=df+1e-12;cnt['joint_word_POVM_shift']+=len(p0)
# Fano with one shared library index over dates; random adversarially chosen predictions.
for alph in [2,3,5]:
 for q in range(1,6):
  for it in range(20):
   nx=5;w=rng.random(nx);w/=w.sum(); idx=rng.integers(0,3,nx);em=rng.random((nx,q,alph));em/=em.sum(axis=2)[:,:,None]
   outs=np.array(list(itertools.product(range(alph),repeat=q)));dist=np.zeros(len(outs));pred=rng.integers(0,alph,(3,q));err=0.
   for i in range(nx):
    dist+=w[i]*np.prod(np.array([em[i,j,outs[:,j]] for j in range(q)]),axis=0)
    err+=w[i]*np.mean([1-em[i,j,pred[idx[i],j]] for j in range(q)])
   I=np.bincount(idx,weights=w,minlength=3)
   assert ent(dist)<=ent(I)+q*(binary(err)+err*np.log(alph-1))+1e-12;cnt['genuine_multidate_Fano']+=1
print(json.dumps({'status':'PASS','checks':dict(cnt),'errors':dict(errors),'scope':'finite actual Gaussian frame and independent algebraic/Fano checks; not a derivation of the asymptotic native entropic uncertainty input'},indent=2))
