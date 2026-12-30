from fractions import Fraction as F
import math,json,numpy as np
l=F(291,50);a=F('1.414214');b=F('2.412467');c=F('.586210');d=F('.577745')
assert a*a>2 and b*b<l and c*c<2/l and d*d>2/(l+1/l)
bd=a/(b-1)-c+d;assert bd<F('.994')
# Rational cone margin, using 5.828 < lambda < 5.829, delta=1e-8.
e=F(1,10**8);t=F(1,10**4);lo=F('5.828');hi=F('5.829')
assert F('1.414')**2<2 and F('1.4145')**2>2
assert hi*e + (1+e)*t/lo<F('0.00002')
assert (1-t)*(lo-F('0.000001'))>l
# Independent small finite Weyl-frame identity replay on random unitaries.
rng=np.random.default_rng(123);err=0;ineq=0
for n in [3,5,7]:
 g=rng.normal(size=n)+1j*rng.normal(size=n);g/=np.linalg.norm(g)
 gs=np.array([np.roll(g,a)*np.exp(2j*np.pi*b*np.arange(n)/n) for a in range(n) for b in range(n)])
 E=np.einsum('xi,xj->xij',gs,gs.conj())/n
 U=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))[0]
 for j in range(-9,10):
  V=np.linalg.matrix_power(U,j);q=np.einsum('xi,ij,xj->x',gs.conj(),V,gs)
  B=np.einsum('x,xij->ij',q,E);M=np.einsum('xij,jk,xkl->il',E,V,E)
  err=max(err,np.max(abs(M-B/n)))
  D=np.einsum('x,xij->ij',abs(q)**2,E)-B.conj().T@B
  assert np.linalg.eigvalsh(D).min()>-1e-12;ineq+=1
assert err<1e-12
print(json.dumps({'strict_sum_rational_upper':str(bd),'decimal':float(bd),'cone_margin':float((1-t)*(lo-F('0.000001'))),'finite_memory_checks':ineq,'max_identity_error':err},indent=2))
