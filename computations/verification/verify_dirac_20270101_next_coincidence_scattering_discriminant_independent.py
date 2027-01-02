"""Independent exact-angle numerical colligation, exterior, and discriminant checks."""
if not __debug__:
 raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import numpy as np
import json

def main():
 rng=np.random.default_rng(856771);matrices=angles=near=disc=rank=0;worst=0.;ww=0.
 for n in (2,3,4,5,6,7):
  for mode in range(6):
   # eigenvectors near identity ensure intensity rank, generic perturbation avoids dark nonstationary states.
   H=rng.standard_normal((n,n))+1j*rng.standard_normal((n,n));H=.13*(H-H.conj().T);V=np.linalg.solve(np.eye(n)-H,np.eye(n)+H);lam=np.exp(1j*rng.uniform(0,2*np.pi,n));
   if mode==1:lam=np.exp(1j*np.linspace(0,2,n)+1j*.07*rng.random(n))
   if mode==2:lam=np.exp(1j*np.linspace(0,.27,n)+1j*.01*rng.random(n))
   U=(V*lam)@V.conj().T;W=np.kron(U,U.conj());p=np.arange(n)*(n+1);q=np.array([i for i in range(n*n) if i not in p]);C=W[np.ix_(q,q)];QW=W[np.ix_(q,p)];PWQ=W[np.ix_(p,q)];PWP=W[np.ix_(p,p)];I=np.eye(n);I0=np.eye(len(q));B=(abs(V)**2)@(abs(V)**2).T;L=2*I0-C-C.conj().T
   eigC=np.linalg.eigvals(C);assert max(abs(eigC))<1
   Dlog=sum(2*np.log(abs(lam[i]-lam[j])) for i in range(n) for j in range(i));BD=np.linalg.slogdet(B)[1];LD=np.linalg.slogdet(L)[1];CD=np.linalg.slogdet(I0-C)[1];e=max(abs(CD-BD-Dlog),abs(LD-BD-2*Dlog),abs(LD-CD-Dlog));assert e<5e-7;disc+=1;worst=max(worst,e)
   for th in (0.,.21,.83,1.56,2.4,4.7):
    z=np.exp(1j*th);R=np.linalg.inv(I0-z*C);Y=z*R@QW;Phi=z*PWP+z*PWQ@Y;Yp=R@QW+z*R@C@R@QW;Phip=PWP+PWQ@Y+z*PWQ@Yp;QQ=I+Y.conj().T@Y
    e=np.linalg.norm(Phi.conj().T@Phi-I);assert e<1e-8
    delta=np.linalg.norm(Phi.conj().T@(z*Phip)-QQ)/max(1.,np.linalg.norm(QQ));assert delta<1e-8;ww=max(ww,delta)
    Qlog=np.linalg.slogdet(QQ)[1];PL=np.linalg.slogdet(2*I0-z*C-z.conjugate()*C.conj().T)[1];Zlog=np.linalg.slogdet(I0-z*C)[1]
    assert abs(Qlog-PL+2*Zlog)<1e-7;angles+=1
    if th==0:
     assert np.linalg.norm(Phi-I)<1e-8 and np.linalg.norm(QQ-np.linalg.inv(B))/max(1.,np.linalg.norm(QQ))<1e-7
     v=n+sum((1-abs(eigC)**2)/abs(1-eigC)**2);assert abs(v-np.trace(QQ).real)<1e-6*max(1,abs(v));near+=1
   for z in (.3,.6+.1j,.92-.2j):
    H0=np.linalg.solve(np.eye(n*n)-z*W,np.eye(n*n))[np.ix_(p,p)];P0=I-np.linalg.inv(H0);Y=z*np.linalg.solve(I0-z*C,QW);assert np.linalg.norm(P0-z*PWP-z*PWQ@Y)<1e-8;matrices+=1
   rank+=1
 print(json.dumps(dict(generic_visible_pair_fixtures=rank,matrix_schur_checks=matrices,unit_circle_delay_and_positive_determinants=angles,real_pin_poisson_delay_checks=near,log_discriminant_factorizations=disc,maximum_log_identity_error=worst,maximum_normalized_matrix_delay_error=ww),sort_keys=True))
if __name__=='__main__':main()
