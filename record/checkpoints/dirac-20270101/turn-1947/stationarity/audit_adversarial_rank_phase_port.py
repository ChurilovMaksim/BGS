if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from hashlib import sha256
from collections import Counter
from itertools import product
import json
from math import pi
import numpy as np
from scipy.integrate import quad
EXP='0063a6c5ad1244801976d80d80667518a65849ff6621288bdbc46a1221244dd7'
def fs(x,N,R):return np.sin(2*pi*x/N)/(N*(2*np.sinh(pi*R/N)**2+2*np.sin(pi*x/N)**2))
def fps(x,N,R):
 c=np.cosh(2*pi*R/N);t=2*pi*x/N;D=2*np.sinh(pi*R/N)**2+2*np.sin(t/2)**2;return 2*pi*(c*np.cos(t)-1)/(N*N*D*D)
def main():
 p=Path(__file__).parent.parent/'new_mechanism/native_adversarial_rank_phase_port_mark_transfer.md';assert sha256(p.read_bytes()).hexdigest()==EXP
 counts=Counter();r=np.random.default_rng(20270101);errors=Counter()
 for n in (3,5,7,9,13):
  U=np.linalg.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))[0];V=U.copy()
  for rr in (1,2,3):
   x=r.normal(size=n)+1j*r.normal(size=n);x/=np.linalg.norm(x);V=(np.eye(n)-2*np.outer(x,x.conj()))@V
   a=np.eye(n,dtype=complex);b=a.copy()
   for m in range(1,8):
    a=a@V;b=b@U;D=a-b;sing=np.linalg.svd(D,compute_uv=False);assert sum(sing>1e-10)<=rr*m and sing.max()<2+1e-11;assert np.sum(abs(np.diag(D)))<=sing.sum()+1e-11;assert np.sum(abs(np.diag(a)))<=np.sum(abs(np.diag(b)))+2*m*rr+1e-11;counts['exact_rank_power_and_trace_domination']+=1
   # Explicit shifted positive Fejer arc estimate for arbitrary current eigenbasis.
   z,Q=np.linalg.eig(V);prob=abs(Q)**2;angles=np.angle(z)
   for T in (2,3,7):
    for t in r.uniform(-pi,pi,5):
     d=np.angle(np.exp(1j*(angles-t)));Fej=np.abs(np.sum(np.exp(1j*np.outer(d,np.arange(T))),axis=1))**2/T
     hit=abs(d)<=pi/(2*T);mcap=prob[:,hit].sum(1);fw=prob@Fej;assert np.max(mcap-fw/(.4*T))<=1e-10;counts['translated_Fejer_positive_projector']+=n
 for n in (3,5,7,9):
  C=np.linalg.qr(r.normal(size=(n,n))+1j*r.normal(size=(n,n)))[0];P=abs(C)**2;cov=np.eye(n)-P@P.T;
  if n<=7:
   phase=np.array(list(product((1,1j,-1,-1j),repeat=n)),dtype=complex);A=phase@C.T;W=abs(A)**2;emp=(W-1).T@(W-1)/len(phase);err=max(abs((emp-cov).ravel()));errors['exact_Steinhaus_covariance']=max(errors['exact_Steinhaus_covariance'],err);assert err<7e-13;counts['exact_phase_pair_covariance']+=n*n
  bits=np.array(list(product((-1,1),repeat=n)),float);t=r.normal(size=n)+1j*r.normal(size=n);B=C.conj().T@(t[:,None]*C)
  for j in range(n):
   f=np.exp(2j*pi*j*np.arange(n)/n);M=f.conj()[:,None]*B*f[None,:];V=bits*f[None,:];a=abs(V@C.T)**2;z=(a-1)@t;check=sum(abs(M[x,y]+M[y,x])**2 for x in range(n) for y in range(x+1,n));err=abs(np.mean(abs(z)**2)-check);assert err<2e-10 and check<=2*np.sum(abs(t)**2)+1e-11;errors['binary_complex_tail']=max(errors['binary_complex_tail'],err);counts['binary_exact_complex_tail']+=1
 for n in (31,101,503):
  for R in (.8,1.3,2.1,4.9):
   a=quad(lambda x:fs(x,n,R)**2,-n/2,n/2,epsabs=1e-10)[0];b=quad(lambda x:fps(x,n,R)**2,-n/2,n/2,epsabs=1e-10)[0];assert a*R<3 and b*R**3<12;counts['full_regularized_cot_tail']+=2
 print(json.dumps({'status':'PASS','source':EXP,'counts':dict(counts),'max_errors':dict(errors)},sort_keys=True))
if __name__=='__main__':main()
