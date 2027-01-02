import json, math
import numpy as np
import scipy.linalg as la
rg=np.random.default_rng(20270102)
num=0;detct=0;innerct=0;rankct=0;delayct=0;maxcoll=0.;maxdet=0.;maxinner=0.;maxrank=0.;maxdelay=0.;maxmean=0.
def unitary(n):
 a=rg.normal(size=(n,n))+1j*rg.normal(size=(n,n));q,r=np.linalg.qr(a);return q*np.exp(-1j*np.angle(np.diag(r)))[None,:]
for N in (2,3,5,9):
 for rep in range(6):
  U=unitary(N);V=unitary(N);lam=rg.uniform(.05,.87,N)
  if rep==0:lam[0]=1
  Q=(V*lam[None,:])@V.conj().T;G=(V*np.sqrt(1-lam*lam)[None,:])@V.conj().T
  I=np.eye(N);A=U@Q;B=U@G;C=G;D=-Q;coll=np.block([[A,B],[C,D]])
  err=np.linalg.norm(coll.conj().T@coll-np.eye(2*N));maxcoll=max(maxcoll,float(err));num+=1
  if err>1e-10:raise ArithmeticError('colligation')
  def UK(K):return A+B@K@np.linalg.solve(I-D@K,C)
  if np.linalg.norm(UK(I)-U)>1e-10:raise ArithmeticError('feedback native')
  def S(z):return D+z*C@np.linalg.solve(I-z*A,B)
  def Sprime(z): R=np.linalg.inv(I-z*A);return C@R@R@B
  for rep2 in range(6):
   K=unitary(N);Vclosed=UK(K);z=rg.uniform(0,.95)*np.exp(1j*rg.uniform(-np.pi,np.pi));
   lhs=np.linalg.det(I-z*Vclosed);rhs=np.linalg.det(I-z*A)*np.linalg.det(I-S(z)@K)/np.linalg.det(I-D@K)
   e=abs(lhs-rhs)/(1+abs(lhs));maxdet=max(maxdet,float(e));detct+=1
   if e>1e-10 or np.linalg.norm(Vclosed.conj().T@Vclosed-I)>1e-10:raise ArithmeticError(('det feedback',N,rep,e))
   w=rg.uniform(0,.95)*np.exp(1j*rg.uniform(-np.pi,np.pi));Rz=np.linalg.inv(I-z*A);Rw=np.linalg.inv(I-w*A)
   e=np.linalg.norm(I-S(z).conj().T@S(w)-(1-np.conj(z)*w)*B.conj().T@Rz.conj().T@Rw@B);maxinner=max(maxinner,float(e));innerct+=1
   if e>1e-10:raise ArithmeticError(('inner relation',N,rep,e))
   zz=np.exp(1j*rg.uniform(-np.pi,np.pi));R=np.linalg.inv(I-zz*A);T1=S(zz).conj().T@(zz*Sprime(zz));T2=B.conj().T@R.conj().T@R@B;e=np.linalg.norm(T1-T2);maxdelay=max(maxdelay,float(e));delayct+=1
   if e>1e-9 or np.linalg.norm(S(zz).conj().T@S(zz)-I)>1e-10 or np.min(np.linalg.eigvalsh(T2))<-1e-10:raise ArithmeticError('delay')
   y=rg.normal(size=N)+1j*rg.normal(size=N);y/=np.linalg.norm(y);b=G@np.linalg.solve(I+Q,y);t=np.vdot(b,b).real
   zcot=rg.uniform(-4,4);u=(zcot+1j)/(zcot-1j);K1=I+(u-1)*np.outer(y,y.conj());act=UK(K1)
   if t<1e-12:pred=U
   else:
    w=b/np.sqrt(t);ue=(zcot+1j*t)/(zcot-1j*t);pred=U@(I+(ue-1)*np.outer(w,w.conj()))
   e=np.linalg.norm(act-pred);maxrank=max(maxrank,float(e));rankct+=1
   if e>1e-10:raise ArithmeticError(('rank feedback',N,rep,e))
  # exact finite Lyapunov sum via linear algebra (rather than quadrature)
  X=la.solve_discrete_lyapunov(A,B@B.conj().T);e=np.linalg.norm(X-I);maxmean=max(maxmean,float(e));
  if e>1e-9:raise ArithmeticError(('delay trace mean',N,rep,e))
print(json.dumps(dict(colligation_controls=num,feedback_determinant_controls=detct,inner_identity_controls=innerct,boundary_delay_controls=delayct,rank_one_cot_renormalization_controls=rankct,mean_delay_Lyapunov_controls=num,max_colligation_error=maxcoll,max_feedback_error=maxdet,max_inner_error=maxinner,max_delay_error=maxdelay,max_rank_one_error=maxrank,max_mean_delay_error=maxmean),sort_keys=True,indent=2))
