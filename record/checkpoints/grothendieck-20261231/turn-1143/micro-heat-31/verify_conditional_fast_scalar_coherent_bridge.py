import json, numpy as np
rng=np.random.default_rng(20261231)
def req(t,msg):
 if not t: raise RuntimeError(msg)
errs=[]; tail_err=[];fourier_hs=[]
for n in [5,7,9,11,15,21]:
 x=np.arange(n);d=(x+n//2)%n-n//2;win=np.exp(-d*d/(2*max(1,n/8)**2));win/=np.linalg.norm(win)
 F=np.exp(-2j*np.pi*x[:,None]*x[None,:]/n)/np.sqrt(n); wF=F@win
 psi=np.empty((n,n,n),complex)
 for q in x:
  for p in x: psi[q,p]=np.roll(win,q)*np.exp(2j*np.pi*p*x/n)
 for _ in range(25):
  f=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));f/=np.linalg.norm(f)
  maskpos=rng.random((n,n))<.5;maskmom=rng.random((n,n))<.5 # [q,u],[p,v], excluded
  g=np.einsum('qpx,ux->qpu',psi.conj(),f);G=np.einsum('vu,qpu->qpv',F,g);fF=F@f@F.T
  lhs0=np.sum(abs(g)**2)/n
  lhs=np.sum(abs(g)**2*maskpos[:,None,:])/n
  rhs=sum(abs(f[u,xx])**2*abs(win[(xx-q)%n])**2*maskpos[q,u] for u in x for xx in x for q in x)
  lhsF=np.sum(abs(G)**2*maskmom[None,:,:])/n
  rhsF=sum(abs(fF[v,yy])**2*abs(wF[(yy-p)%n])**2*maskmom[p,v] for v in x for yy in x for p in x)
  errs.extend([abs(lhs0-1),abs(lhs-rhs),abs(lhsF-rhsF)]);req(max(errs)<1e-11,'dual exact masks')
  # support on circular |u+x|<=1, conditional transfer using |x-q|<=1, hence |u+q|<=2
  u=x[:,None];xx=x[None,:];band=abs((u+xx+n//2)%n-n//2)<=1
  fb=f*band;leak=np.linalg.norm(f*(~band))**2
  gb=np.einsum('qpx,ux->qpu',psi.conj(),f)
  wrong=abs((x[:,None]+x[None,:]+n//2)%n-n//2)>2
  err=np.sum(abs(gb)**2*wrong[:,None,:])/n
  tail=sum(abs(win[z])**2 for z in x if abs(d[z])>1)
  tail_err.append(err-leak-tail);req(err<=leak+tail+1e-12,'tail inequality')
  I=rng.choice(n,size=int(rng.integers(1,n)),replace=False);J=rng.choice(n,size=int(rng.integers(1,n)),replace=False)
  r=np.linalg.norm(F[np.ix_(J,I)],'fro');fourier_hs.append(abs(r-(len(I)*len(J)/n)**.5));req(fourier_hs[-1]<1e-12,'Fourier HS')
print(json.dumps(dict(case_count=150,exact_three_identities=450,max_abs_error=max(errs),tail_cases=150,max_tail_signed_slack=max(tail_err),fourier_hs_cases=150,max_fourier_hs_error=max(fourier_hs)),indent=2))
