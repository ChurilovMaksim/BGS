import numpy as np
def check(ok):
    if not ok: raise AssertionError("explicit numerical control")
rng=np.random.default_rng(42); checks=0
for n in (2,3,7,10):
 for _ in range(10):
  un=lambda:np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
  U=un(); Z=un(); I=np.eye(n); q=rng.uniform(0,.8,n)
  Q=(Z*q)@Z.conj().T; G=(Z*np.sqrt(1-q*q))@Z.conj().T; A=U@Q; B=U@G
  M=np.block([[A,B],[G,-Q]])
  for th in rng.uniform(-np.pi,np.pi,5):
   z=np.exp(1j*th);R=np.linalg.inv(I-z*A);S=-Q+z*G@R@B; delay=B.conj().T@R.conj().T@R@B
   val=np.linalg.det(M)*np.linalg.det(A.conj().T-z*I)/np.linalg.det(I-z*A)
   check(abs(np.linalg.det(S)-val)<1e-8);checks+=1
   power=I.copy();total=n
   for k in range(1,151):
    power=power@A;total+=2*np.real(z**k*np.trace(power))
   check(abs(np.trace(delay)-total)<1e-8);checks+=1
print('PASS',checks)
