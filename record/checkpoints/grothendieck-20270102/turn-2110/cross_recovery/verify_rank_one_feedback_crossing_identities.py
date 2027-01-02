import numpy as np
def check(ok):
    if not ok: raise AssertionError("explicit numerical control")
rng=np.random.default_rng(99817); checks=0
for n in (2,3,7,10):
 for hard in (False,True):
  for _ in range(10):
   un=lambda:np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
   U=un(); Z=un(); I=np.eye(n)
   q=np.r_[np.zeros(n//2),np.ones(n-n//2)] if hard else rng.uniform(0,.98,n)
   Q=(Z*q)@Z.conj().T; G=(Z*np.sqrt(1-q*q))@Z.conj().T; A=U@Q; B=U@G
   y=rng.normal(size=n)+1j*rng.normal(size=n);y/=np.linalg.norm(y)
   for K in (un(),I+(np.exp(2.4j)-1)*np.outer(y,y.conj())):
    F=np.linalg.inv(I+Q@K); W=Q+G@K@F@G; E=F@G; UK=U@W
    check(np.linalg.norm(F@G@G@F.conj().T-F-F.conj().T+I)<1e-8);checks+=1
    check(np.linalg.norm(W.conj().T@G@K@F-G@F.conj().T)<1e-8);checks+=1
    check(np.linalg.norm(UK.conj().T@UK-I)<1e-8);checks+=1
    for z in (.7*np.exp(.3j),np.exp(-.4j)):
     R=np.linalg.inv(I-z*A);S=-Q+z*G@R@B; SK=S@K
     H=np.linalg.solve(I-SK,I+SK)
     target=E@np.linalg.solve(I-z*UK,I+z*UK)@E.conj().T+F-F.conj().T
     check(np.linalg.norm(H-target)<1e-6);checks+=1
    # each exact closed eigenangle crossing and its lower slope
    vals,vecs=np.linalg.eig(UK)
    for v in vals:
     z=1/v; R=np.linalg.inv(I-z*A);SK=(-Q+z*G@R@B)@K
     eig,vs=np.linalg.eig(SK); j=np.argmin(abs(eig-1)); yy=vs[:,j]; yy/=np.linalg.norm(yy)
     check(abs(eig[j]-1)<1e-7);checks+=1
     xx=z*R@B@K@yy; lower=1/np.linalg.norm(F,2)
     check(np.linalg.norm(xx)>=lower-1e-7);checks+=1
     check(np.linalg.norm((I+Q@K)@yy-G@xx)<1e-7);checks+=1
print('PASS',checks)
