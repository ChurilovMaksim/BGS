#!/usr/bin/env python3
import json
if not __debug__:raise RuntimeError('Assertions required')
import numpy as np
rng=np.random.default_rng(42)
def bracket(a,b):return a@b-b@a
def fn(a):return float(np.linalg.norm(a))
rows=[]
for r in (2,3,5,8):
 for trial in range(5):
  a,b,c=rng.uniform(.015,.07,size=3)
  theta=np.linspace(.13,2.4,r)+rng.uniform(-.01,.01,size=r);C=np.diag(np.exp(1j*theta));I=np.eye(r)
  gram=np.block([[I,np.sqrt(a)*I,np.sqrt(b)*I],[np.sqrt(a)*I,I,np.sqrt(c)*C],[np.sqrt(b)*I,np.sqrt(c)*C.conj().T,I]])
  val,vec=np.linalg.eigh(gram);assert val.min()>.4
  T=(vec*np.sqrt(val))@vec.conj().T;tp,tq,tr=np.split(T,3,axis=1);P,Q,R=(s@s.conj().T for s in (tp,tq,tr));Id=np.eye(3*r)
  K=P@Q@(Id-P)/np.sqrt(a*(1-a));L=P@R@(Id-P)/np.sqrt(b*(1-b));M=K@L.conj().T;X=bracket(K,L.conj().T)
  expected=tp@((np.sqrt(c)*C-np.sqrt(a*b)*I)/np.sqrt((1-a)*(1-b)))@tp.conj().T
  err=max(fn(K@K.conj().T-P),fn(L@L.conj().T-P),fn(M-expected),fn(bracket(X,K)-2*M@K),fn(bracket(X.conj().T,K)-M.conj().T@K-L),fn(P@Q@(Id-P)-(bracket(P,Q)+bracket(P,bracket(P,Q)))/2))
  assert err<1e-12
  powers=[K]
  for j in range(1,r):powers.append(bracket(X,powers[-1])/2)
  # Select one internal eigenphase by polynomial interpolation in actual M|_P.
  eig=(np.sqrt(c)*np.exp(1j*theta)-np.sqrt(a*b))/np.sqrt((1-a)*(1-b));coeff=np.polynomial.polynomial.polyfromroots(eig[1:]);coeff/=np.polynomial.polynomial.polyval(eig[0],coeff)
  Z=sum(cc*vv for cc,vv in zip(coeff,powers));sing=np.linalg.svd(Z,compute_uv=False);sel=tp[:,[0]]@tp[:,[0]].conj().T
  lp=[L]
  for j in range(1,r):lp.append(bracket(X,lp[-1])-powers[j-1])
  W=sum(cc*vv for cc,vv in zip(coeff,lp));mm=eig[0];Y=(W-mm.conjugate()*Z)/np.sqrt(1-abs(mm)**2);zsel=Y.conj().T@Y;qsel=Z.conj().T@Z
  ferr=max(fn(Z@Z.conj().T-sel),fn(Z@Z),fn(bracket(Z,Z.conj().T)-(sel-Z.conj().T@Z)),fn(Y@Y.conj().T-sel),fn(qsel@zsel),fn(sel@zsel),abs(np.trace(zsel)-1))
  assert ferr<2e-8 and sing[0]>1-1e-8 and sing[1]<1e-8
  rows.append({'r':r,'trial':trial,'max_identity_error':err,'filter_residual':ferr,'coefficient_l1':float(np.sum(abs(coeff)))})
print(json.dumps({'status':'PASS','rows':rows},indent=2))
