"""Finite exact-structure diagnostics of coincidence discriminant and delay pin."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,json,numpy as np

def main():
  rng=np.random.default_rng(202701011453);tests=angles=0;worst=0.;worstdet=0.;worsttrace=0.
  def haar(n):
    Z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(Z);return q*(np.diag(r)/abs(np.diag(r)))
  for n in (2,3,4,5,7,9):
    for k in range(10):
      V=haar(n);M=abs(V)**2;B=M@M.T
      if np.linalg.cond(B)>1e8:continue
      lam=np.exp(2j*np.pi*rng.random(n));U=(V*lam)@V.conj().T;W=np.kron(U,U.conj());ids=np.flatnonzero([i//n==i%n for i in range(n*n)]);sel=np.flatnonzero([i//n!=i%n for i in range(n*n)])
      A=W[np.ix_(ids,ids)];D=W[np.ix_(sel,sel)];X=W[np.ix_(sel,ids)];Y=W[np.ix_(ids,sel)];I=np.eye(n);J=np.eye(n*n-n);L=2*J-D-D.conj().T
      assert np.linalg.eigvalsh(L).min()>-1e-11
      disc=sum(2*math.log(abs(lam[i]-lam[j])) for i in range(n) for j in range(i))
      logB=np.linalg.slogdet(B)[1];logC=np.linalg.slogdet(J-D)[1];logL=np.linalg.slogdet(L)[1]
      err=max(abs(logC-logB-disc),abs(logL-logB-2*disc),abs(logL-logC-disc));worstdet=max(worstdet,err);assert err<1e-3
      R=np.linalg.solve(J-D,X);T=I+R.conj().T@R;Bi=np.linalg.inv(B)
      err=float(np.linalg.norm(T-Bi)/np.linalg.norm(Bi));worst=max(worst,err);assert err<1e-3
      eig=np.linalg.eigvals(D);poisson=n+np.sum((1-abs(eig)**2)/abs(1-eig)**2);err=abs(poisson-np.trace(Bi).real)/np.trace(Bi).real;worsttrace=max(worsttrace,err);assert err<1e-3
      for zz in (1, np.exp(.37j),np.exp(1.7j)):
        R0=np.linalg.solve(J-zz*D,X);F0=zz*A+zz**2*Y@R0;Der=zz*A+2*zz**2*Y@R0+zz**3*Y@np.linalg.solve(J-zz*D,D@R0);Qi=F0.conj().T@Der;G=I+R0.conj().T@R0
        err=np.linalg.norm(Qi-G)/np.linalg.norm(G);assert err<1e-8
        target=np.linalg.slogdet(2*J-zz*D-zz.conjugate()*D.conj().T)[1]-2*np.linalg.slogdet(J-zz*D)[1];assert abs(target-np.linalg.slogdet(G)[1])<1e-3;angles+=1
      tests+=1
  print(json.dumps({'complete_pin_factorization_controls':tests,'all_angle_delay_controls':angles,'worst_logdet_identity_error':worstdet,'worst_delay_inverse_relative_error':worst,'worst_poisson_trace_relative_error':worsttrace},indent=2,sort_keys=True))
if __name__=='__main__':main()
