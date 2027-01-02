import numpy as np,json
from itertools import product
rng=np.random.default_rng(20270102);cnt=0;worst=0.
def check(a,b):
 global cnt,worst
 e=float(np.max(np.abs(a-b)));cnt+=1;worst=max(worst,e)
 if e>1e-8: raise RuntimeError((a,b,e))
for N in (3,5,7,9):
 th=rng.uniform(-np.pi,np.pi,N);lam=np.exp(1j*th)
 def p(k):return np.sum(lam**k)
 for M in (2,3,7,12):
  gap=th[:,None]-th[None,:];S=sum(lam[:,None]**m*lam[None,:]**(M-m) for m in range(1,M));A=np.sum(S)
  for k in (-19,-3,-1,0,1,2,13):
   sh=sum(p(j)*p(M-j) for j in range(1+k,M+k));check(np.sum(np.exp(1j*k*gap)*S),sh)
  check(np.sum((2-2*np.cos(gap))*S),2*p(1)*p(M-1)-2*N*p(M))
  for K in (2,5,13):
   ks=np.arange(-K,K+1);a=np.exp(-.3*ks**2);a/=a.sum()
   win=sum(w*np.exp(1j*k*gap) for k,w in zip(ks,a));check(np.sum((1-win)*S),sum(w*(A-sum(p(j)*p(M-j) for j in range(1+k,M+k))) for k,w in zip(ks,a)))
# actual finite physical delayed bilinear chord
for N in (3,5):
 v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v);t=np.arange(N)
 vs=[np.exp(2j*np.pi*b*t/N)*np.roll(v,a) for a,b in product(range(N),repeat=2)]
 Q,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)));U=(Q*np.exp(1j*rng.uniform(-np.pi,np.pi,N)))@Q.conj().T
 def P(k):return np.linalg.matrix_power(U,k)
 def p(k):return np.trace(P(k))
 for M,k in product((3,5),(-2,0,3)):
  pp=[P(m) for m in range(M+1)];pk=P(k);total=0.
  for x,y,z in product(vs,vs,(1,1j,-1,-1j)):
   X=np.outer(y,x.conj());H=z*X+np.conj(z)*X.conj().T;K=pk@H@pk.conj().T
   q=sum(np.trace(H@pp[m]@K@pp[M-m])+np.trace(K@pp[m]@H@pp[M-m]) for m in range(1,M))+np.trace((H@K+K@H)@pp[M])
   total+=M*np.imag(q*np.conj(p(M)))/(4*N**4)
  expected=2*M/N**2*np.imag((sum(p(j)*p(M-j) for j in range(1+k,M+k))+sum(p(j)*p(M-j) for j in range(1-k,M-k))+p(k)*p(M-k)+p(-k)*p(M+k))*np.conj(p(M)))
  check(total,expected)
print(json.dumps({'checks':cnt,'result':'PASS','worst_absolute_error':worst},sort_keys=True))
