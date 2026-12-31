import numpy as np
from fractions import Fraction as Q
rng=np.random.default_rng(20261231)
cnt=0; rowerr=0.; rhsratio=0.
for n in (3,5,7,9,11):
 for _ in range(12):
  g=rng.normal(size=n)+1j*rng.normal(size=n);g/=np.linalg.norm(g)
  grid=np.array([(a,b) for a in range(n) for b in range(n)])
  atoms=np.array([np.roll(g,a)*np.exp(2j*np.pi*b*np.arange(n)/n) for a,b in grid])
  V=atoms.conj()/np.sqrt(n)
  assert np.linalg.norm(V.conj().T@V-np.eye(n))<1e-12
  raw=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));T=np.linalg.qr(raw)[0]
  K=T@atoms.T;G=atoms.conj()@K
  err=np.max(abs(np.sum(abs(G)**2,axis=1)/n-1));rowerr=max(rowerr,err)
  assert err<1e-12 and np.max(abs(np.sum(abs(G)**2,axis=0)/n-1))<1e-12
  lifted=V@T@V.conj().T
  for z in grid[::max(1,n//2)]:
   d=np.abs(grid-z);d=np.minimum(d,n-d)
   k=np.exp(-np.sum(d*d,axis=1)/(0.3*n)**2)
   A=V.conj().T@(k[:,None]*V);C=A@T-T@A
   CL=(k[:,None]-k[None,:])*lifted
   assert np.linalg.norm(C-V.conj().T@CL@V)<1e-12
   lhs=np.linalg.norm(C)**2/n;rhs=np.sum(abs(k[:,None]-k[None,:])**2*abs(G)**2)/n**3
   assert lhs<=rhs+1e-12
   if rhs>0:rhsratio=max(rhsratio,lhs/rhs)
   cnt+=1
# Exact stationary permutation products, first-hit multiplicity. Rates are rational,
# threshold varies, variable stopping times remain arbitrary.
stopcnt=0;maxfib=0
for n in range(3,41):
 for _ in range(30):
  p=rng.permutation(n); r=[Q(int(x),100) for x in rng.integers(550,610,size=n)]
  threshold=Q(int(rng.integers(20,100000)),1)
  end=[]
  for x in range(n):
   z=x;P=Q(1)
   while P<threshold:
    P*=r[z];z=p[z]
   end.append(z)
  multiplicity=np.bincount(end,minlength=n)
  assert max(multiplicity)<=2
  maxfib=max(maxfib,max(multiplicity));stopcnt+=n
# Exponent guards, deliberately conservative.
b=Q(99,100);eps0=Q(1,100);eps1=Q(2,100)
sigma=Q(1,5);a=Q(3,5);zeta=Q(1,20);Kloss=Q(1,100);c=Q(6,100)
assert 2-2*a-2*zeta==Q(7,10)
assert a-sigma-(1+zeta)*eps0==Q(779,2000)
assert sigma*b-3*Kloss-2*c==Q(48,1000)
assert c*b-(1+Kloss)*eps1==Q(392,10000)
print('PASS coherent Naimark',cnt,'row max',rowerr,'HS ratio',rhsratio)
print('PASS exact variable stop',stopcnt,'maximum fibers',maxfib)
print('PASS rational margins .7 .3895 .048 .0392')
