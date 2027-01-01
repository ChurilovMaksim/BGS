"""Independent exact-shaped gap-pencil, rank interlacing, pulse and derivative tests."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np
import json
from scipy.linalg import eigvalsh

def main():
 rng=np.random.default_rng(10887);cong=rank=local=abel=pos=0;worst=0.
 for n in (3,4,5,7,9):
  for typ in range(5):
   G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));G=.09*(G-G.conj().T);V=np.linalg.solve(np.eye(n)-G,np.eye(n)+G);theta=rng.uniform(0,2*np.pi,n);theta=theta if typ!=1 else theta/5;lam=np.exp(1j*theta);U=(V*lam)@V.conj().T;W=np.kron(U,U.conj());p=np.arange(n)*(n+1);q=np.array([i for i in range(n*n) if i not in p]);C=W[np.ix_(q,q)];A=np.eye(len(q))-C;S=(A+A.conj().T)/2;K=(A-A.conj().T)/(2j);g=eigvalsh(K,S);T=-np.linalg.solve(A,A.conj().T);good=np.array([-1/np.tan((theta[i]-theta[j])/2) for i in range(n) for j in range(n) if i!=j]);good.sort();e=np.linalg.norm(g-good)/max(1,np.linalg.norm(good));assert e<1e-6;worst=max(worst,float(e));cong+=1
   for m in (-11,-3,1,2,7,17):
    z=-(1-1j*g)/(1+1j*g);q0=abs(np.sum(lam**m))**2;assert abs(n+sum(z**m)-q0)<1e-6*max(1,q0);cong+=1
   if typ==0:
    for r in (1,2,4):
     d=len(q);J=np.linalg.qr(rng.normal(size=(d,d-r))+1j*rng.normal(size=(d,d-r)))[0];gp=eigvalsh(J.conj().T@K@J,J.conj().T@S@J)
     for x in np.linspace(-9,9,23):assert abs(sum(g>x)-sum(gp>x))<=r;rank+=1
     assert max(gp-g[r:])<1e-6*max(1,max(abs(g))) and max(g[:-r]-gp)<1e-6*max(1,max(abs(g)))
   for a in (.37,1.,2.,4.):
    xx=sum(g*g/(a*a*n*n+g*g))/n;yy=-np.trace(K@np.linalg.solve(a*n*S+1j*K,np.eye(len(q)))).imag/n;assert abs(xx-yy)<1e-8;pos+=1
    z=np.exp(-a/n);d=np.linalg.slogdet(A+z*A.conj().T)[1]-np.linalg.slogdet(A)[1];ds=sum(np.log(abs(1-z*t)) for t in (lam[i]*lam[j].conjugate() for i in range(n) for j in range(n) if i!=j));assert abs(d-ds)<1e-7;abel+=1
    r=(a*n-1)/(a*n+1);theta2=np.array([(theta[i]-theta[j]) for i in range(n) for j in range(n) if i!=j]);Z=(1-r)**2*np.cos(theta2/2)**2/abs(1-r*np.exp(1j*theta2))**2;assert abs(sum(Z)/n-xx)<1e-6;local+=1
 print(json.dumps(dict(gap_spectrum_and_signed_power_tests=cong,rank_counting_thresholds=rank,normalized_positive_pencil_resolvents=pos,finite_angular_Cauchy_form=local,full_signed_Abel_determinants=abel,maximum_normalized_gap_recovery_error=worst),sort_keys=True))
if __name__=='__main__':main()
