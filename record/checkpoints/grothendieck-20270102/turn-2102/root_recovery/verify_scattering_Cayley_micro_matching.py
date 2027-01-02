import json, math
import numpy as np
import scipy.linalg as la
rg=np.random.default_rng(20270102)
c1=c2=0;max_cayley=0.;max_relative_bound=0.;max_scatter_op=0.
for N in (11,31,71,121):
 for rep in range(4):
  # arbitrary deterministic toy eigenphases, deliberately off every pole.
  th=2*np.pi*(np.arange(N)+.31)/N
  if rep%2:th+=rg.uniform(-.2,.2,N)/N
  a=.12 if rep<2 else .24;R= min(18.,N*.4);near=np.flatnonzero(np.abs((th+np.pi)%(2*np.pi)-np.pi)<=R/N);far=np.setdiff1d(np.arange(N),near)
  D=np.zeros((N,N),complex);D[np.ix_(near,near)]=a*np.eye(len(near));D[np.ix_(far,far)]=.42*np.eye(len(far));B=rg.normal(size=(len(near),len(far)))+1j*rg.normal(size=(len(near),len(far)))
  if B.size:B*=.13*math.sqrt(a*.42)/max(1.,np.linalg.norm(B,2));D[np.ix_(near,far)]=B;D[np.ix_(far,near)]=B.conj().T
  vals,vec=np.linalg.eigh(D)
  if vals.min()<-1e-12 or vals.max()>1:raise ArithmeticError('positive contraction')
  Q=(vec*((1-vals)/(1+vals))[None,:])@vec.conj().T;G=(vec*(2*np.sqrt(vals)/(1+vals))[None,:])@vec.conj().T;L=(vec*np.sqrt(vals)[None,:])@vec.conj().T
  I=np.eye(N);U=np.diag(np.exp(1j*th));A=U@Q
  for z in (.7*np.exp(.3j),.96*np.exp(-.4j),1+0j):
   S=-Q+z*G@np.linalg.solve(I-z*A,U@G)
   left=2*np.linalg.inv(I-S)-I;right=L@(2*np.linalg.inv(I-z*U)-I)@L
   e=np.linalg.norm(left-right)/(1+np.linalg.norm(right));max_cayley=max(max_cayley,float(e));c1+=1
   if e>1e-9:raise ArithmeticError(('Cayley',N,rep,z,e))
  X=np.diag(1/np.tan(th/2)/N);Y=L@X@L/a
  ev=np.linalg.eigvalsh(X);sv=np.linalg.eigvalsh(Y);e=np.max(np.abs(ev-sv));Xfar=X.copy();Xfar[np.ix_(near,near)]=0
  bound=(1+np.linalg.norm(D,2)/a)*np.linalg.norm(Xfar,2)
  if e>bound+1e-10:raise ArithmeticError(('Weyl matching',N,rep,e,bound))
  max_relative_bound=max(max_relative_bound,float(e/max(bound,1e-12)));c2+=1
  max_scatter_op=max(max_scatter_op,float(e))
print(json.dumps(dict(Cayley_congruence_controls=c1,near_block_exact_micro_matching_controls=c2,max_Cayley_relative_error=max_cayley,max_matching_over_rigorous_tail_bound=max_relative_bound,max_finite_matching_error=max_scatter_op),sort_keys=True,indent=2))
