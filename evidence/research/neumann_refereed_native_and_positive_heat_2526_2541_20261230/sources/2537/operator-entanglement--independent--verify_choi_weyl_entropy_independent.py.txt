#!/usr/bin/env python3
"""Independent finite Choi difference / conditional rank information audit on actual odd Weyl frames.
No dynamical entropy or asymptotic theorem is inferred by these controls.
"""
import numpy as np, json, math
rng=np.random.default_rng(451230)
max_law=max_marg=max_dom=max_rank_ratio=max_smooth_ratio=0.; cases=controls=0
h2=lambda x: -(x*math.log(x)+(1-x)*math.log(1-x)) if 0<x<1 else 0.
def relinfo(joint):
    p=joint.sum(1); q=joint.sum(0); m=p[:,None]*q[None,:]; keep=joint>1e-300
    return float(np.sum(joint[keep]*np.log(joint[keep]/m[keep])))
for n in [3,5,7,9,13]:
  labels=np.array([(u,v) for u in range(n) for v in range(n)]); j=np.arange(n)
  root=np.exp(2j*np.pi/n)
  W=np.asarray([(root**(u*j))[:,None]*np.roll(np.eye(n,dtype=complex),v,axis=0) for u,v in labels])
  g=sum(np.exp(-np.pi*(j+z*n)**2/n) for z in range(-4,5)); g/=np.linalg.norm(g); G=np.einsum('aij,j->ia',W,g)
  kappa=abs(g.conj()@G)**2/n
  di=(labels[:,None,:]-labels[None,:,:])%n; dflat=(di[:,:,0]*n+di[:,:,1]).ravel()
  def laws(X):
    A=abs(G.conj().T@X@G)**2/n**2
    chord=abs(np.einsum('aji,ij->a',W.conj().transpose(0,2,1),X))**2/n
    # separate direct coefficient check protects conjugate/transposition conventions
    chord2=np.array([abs(np.trace(w.conj().T@X))**2/n for w in W]); assert np.max(abs(chord-chord2))<1e-12
    conv=np.fft.ifft2(np.fft.fft2(chord.reshape(n,n))*np.fft.fft2(kappa.reshape(n,n))).real.ravel()
    diff=np.bincount(dflat,weights=A.ravel(),minlength=n*n)
    L=np.real(np.einsum('ia,ij,ja->a',G.conj(),X@X.conj().T,G))/n
    R=np.real(np.einsum('ia,ij,ja->a',G.conj(),X.conj().T@X,G))/n
    return A,conv,diff,L,R
  for r in sorted(set([1,2,min(3,n),n])):
    for _ in range(8):
      U,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
      V,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
      sv=rng.uniform(.1,1,r); sv/=np.linalg.norm(sv); X=(U[:,:r]*sv)@V[:,:r].conj().T
      A,conv,diff,L,R=laws(X)
      err=np.max(abs(conv-diff)); marg=max(np.max(abs(A.sum(1)-L)),np.max(abs(A.sum(0)-R)))
      max_law=max(max_law,float(err));max_marg=max(max_marg,float(marg));assert err<2e-13 and marg<2e-13 and abs(A.sum()-1)<2e-13
      # An arbitrary stochastic processing of left outcome into a finite alphabet of words.
      proc=rng.dirichlet(np.ones(31)*.2,size=n*n); joint=proc.T@A
      mi=relinfo(joint); assert mi<=math.log(r)+2e-13
      if r>1:max_rank_ratio=max(max_rank_ratio,mi/math.log(r))
      ref=np.real(np.einsum('ia,ij,ja->a',G.conj(),U[:,:r]@U[:,:r].conj().T,G))/(n*r)
      u=proc.T@ref
      cond=np.divide(joint,joint.sum(0)[None,:],out=np.zeros_like(joint),where=joint.sum(0)[None,:]>1e-300)
      mask=joint.sum(0)>1e-14
      dom=np.max(cond[:,mask]/(r*u[:,None]));max_dom=max(max_dom,float(dom));assert dom<1+1e-12
      if r<n:
        eps=.01; X2=math.sqrt(1-eps)*X+math.sqrt(eps)*np.outer(U[:,r],V[:,r].conj()); A2,*_=laws(X2)
        tv=.5*np.abs(A2-A).sum(); assert tv<=math.sqrt(eps)+1e-12
        mi2=relinfo(proc.T@A2); b=math.log(r)+2*h2(math.sqrt(eps))+2*math.sqrt(eps)*math.log(31)
        assert mi2<=b+1e-12
        max_smooth_ratio=max(max_smooth_ratio,mi2/b)
        controls+=5
      controls+=n*n*4+10;cases+=1
print(json.dumps(dict(source='5e7f6f0cf6fafd7fb5c79a674a33233aba834b4bc32467f4d5ca38864d51199d',cases=cases,controls=controls,max_difference_abs_error=max_law,max_marginal_abs_error=max_marg,max_conditional_domination_ratio=max_dom,max_information_log_rank_ratio=max_rank_ratio,max_smooth_continuity_ratio=max_smooth_ratio,result='PASS'),indent=2))
