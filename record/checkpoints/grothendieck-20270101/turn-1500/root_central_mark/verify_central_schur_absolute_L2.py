import json, numpy as np
rng=np.random.default_rng(20270101)
M=2048
ths=2*np.pi*np.arange(M)/M
cases=[]
for n in (5,11,23,41,83):
 for kind in ('unitary','shift','nonnormal','clock','cluster'):
  q,_=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
  if kind=='unitary': A=q@np.diag(np.exp(2j*np.pi*rng.random(n)))@q.conj().T
  elif kind=='shift': A=np.diag(np.ones(n-1),1).astype(complex)
  elif kind=='nonnormal': A=np.diag(np.ones(n-1),1).astype(complex)*.9+np.eye(n)*.1
  elif kind=='clock': A=np.diag(np.exp(2j*np.pi*np.arange(n)/n))
  else: A=np.eye(n,dtype=complex)
  assert np.linalg.norm(A,2)<=1+1e-12
  W=np.diag(np.exp(2j*np.pi*rng.random(n)))
  # z dependent analytic O(N^-2), C=1
  r=np.exp(-1/n); I=np.eye(n); sumdelta=0.; sumhs=0.
  for th in ths:
   z=r*np.exp(1j*th);R=np.linalg.inv(I-z*A); K=-z*R@(W*(.5+.25*z)/n**2)
   assert np.linalg.norm(K,2)<.5
   sign,logmod=np.linalg.slogdet(I+K)
   d=logmod+1j*np.angle(sign)
   sumdelta+=abs(d)**2;sumhs+=np.linalg.norm(R,'fro')**2
  count=len(ths)
  val=sumdelta/count; bound=4/(n*n*(1-r*r))
  assert val <= bound*(1+1e-9)
  assert sumhs/count <= n/(1-r*r)*(1+1e-6)
  cases.append({'N':n,'kind':kind,'L2_squared':val,'theorem_bound':bound})
print(json.dumps({'status':'PASS','cases':cases,'max_ratio':max(c['L2_squared']/c['theorem_bound'] for c in cases)},sort_keys=True))
