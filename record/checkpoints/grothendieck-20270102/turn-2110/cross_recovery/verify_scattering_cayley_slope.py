import numpy as np
def check(ok):
    if not ok: raise AssertionError("explicit numerical control")
rng=np.random.default_rng(998)
checks=0
for n in (2,3,5,8,12):
 for mult in (1,2):
  for hard in (False,True):
   for _ in range(10):
    zeta=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); V=np.linalg.qr(zeta)[0]
    angles=rng.uniform(-3,3,n); angles[:mult]=.37
    U=(V*np.exp(1j*angles))@V.conj().T
    Z=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
    q=np.ones(n) if hard else rng.uniform(0,.99,n)
    if hard:q[:min(n,max(mult+1,n//2))]=0
    Q=(Z*q)@Z.conj().T; G=(Z*np.sqrt(1-q*q))@Z.conj().T; L=(Z*np.sqrt((1-q)/(1+q)))@Z.conj().T
    I=np.eye(n); A=U@Q; B=U@G
    for z in (.87*np.exp(.3j), np.exp(-.69j)):
     R=np.linalg.inv(I-z*A); S=-Q+z*G@R@B
     cay=1j*np.linalg.solve(I-S,I+S)
     target=1j*L@np.linalg.solve(I-z*U,I+z*U)@L
     check(np.linalg.norm(cay-target)<2e-8); checks+=1
    z=np.exp(-.37j); R=np.linalg.inv(I-z*A); S=-Q+z*G@R@B
    Y=L@V[:,:mult]; T=B.conj().T@R.conj().T@R@B
    check(np.linalg.norm(S@Y-Y)<2e-8); checks+=1
    check(np.linalg.norm(Y.conj().T@T@Y-np.eye(mult))<2e-8); checks+=1
    chi=.12; f=(q+np.exp(1j*chi))/(1+q*np.exp(1j*chi)); fp=1j*np.exp(1j*chi)*(1-q*q)/(1+q*np.exp(1j*chi))**2
    exact=(1-q*q)/(1+q*q+2*q*np.cos(chi)); check(np.max(np.abs(-1j*np.conj(f)*fp-exact))<1e-12); checks+=1
print('PASS',checks)
# Additional shifted scalar levels, including hard aperture and complex off-circle.
for n in (2,4,8,12):
 for hard in (False,True):
  for _ in range(10):
   U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
   Z=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
   q=rng.uniform(0,.99,n) if not hard else np.r_[np.zeros(n//2),np.ones(n-n//2)]
   Q=(Z*q)@Z.conj().T; G=(Z*np.sqrt(1-q*q))@Z.conj().T; I=np.eye(n)
   for chi in (-.49,-.007,0,.3):
    u=np.exp(1j*chi); F=np.linalg.inv(I+u*Q); E=G@F; Uchi=U@(Q+u*I)@F
    correction=-2j*np.sin(chi)*Q@np.linalg.inv(I+Q@Q+2*np.cos(chi)*Q)
    for z in (.83*np.exp(.3j),np.exp(-.69j)):
     S=-Q+z*G@np.linalg.solve(I-z*U@Q,U@G)
     cay=np.linalg.solve(I-u*S,I+u*S)
     target=E@np.linalg.solve(I-z*Uchi,I+z*Uchi)@E.conj().T+correction
     check(np.linalg.norm(cay-target)<2e-7); checks+=1
print('PASS total',checks)
