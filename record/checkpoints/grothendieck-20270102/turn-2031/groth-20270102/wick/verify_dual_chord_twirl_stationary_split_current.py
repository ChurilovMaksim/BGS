import numpy as np
import json
from itertools import product
rng=np.random.default_rng(20270102)
count=0;worst=0.
def check(a,b,tol=1e-8):
 global count,worst
 e=np.max(np.abs(a-b)); worst=max(worst,float(e));count+=1
 if e>tol: raise RuntimeError((a,b,e))
for N in (3,5,7):
 t=np.arange(N);v=rng.normal(size=N)+1j*rng.normal(size=N);v/=np.linalg.norm(v)
 Ws=[np.diag(np.exp(2j*np.pi*b*t/N))@np.roll(np.eye(N),a,axis=0) for a,b in product(range(N),repeat=2)]
 vs=[W@v for W in Ws]
 Q,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
 U=(Q*np.exp(1j*rng.uniform(-np.pi,np.pi,N)))@Q.conj().T
 for M in (2,3,5):
  powers=[np.linalg.matrix_power(U,m) for m in range(M+1)]; ps=[np.trace(P) for P in powers]
  def D(G):
   return 2*M*np.imag((sum(np.trace(G@powers[m]@G@powers[M-m]) for m in range(1,M))+np.trace(G@G@powers[M]))*np.conj(ps[M]))
  average=0.; diag=0.
  for x,y in product(vs,repeat=2):
   A=np.outer(x,x.conj());B=np.outer(y,y.conj());X=np.outer(y,x.conj())
   ds=0.
   for z in (1,1j,-1,-1j):
    H=z*X+np.conj(z)*X.conj().T; ds+=D(H)/4
   average+=ds/N**4;diag+=(D(A+B)-D(A)-D(B))/N**4
  expected=4*M/N**2*np.imag(sum(ps[m]*ps[M-m] for m in range(1,M))*np.conj(ps[M]))
  check(average,expected);check(diag,0.)
  for m in range(1,M):
   n=M-m
   check(sum(np.trace(W@powers[m])*np.trace(W.conj().T@powers[n]) for W in Ws)/N,ps[M]);check(sum(np.trace(W@powers[m]@W.conj().T@powers[n]) for W in Ws)/N,ps[m]*ps[n])
for _ in range(60):
 def hyp():
  t=rng.uniform(-.05,.05);R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]);a=rng.uniform(1.5,4)
  return R@np.diag([a,1/a])@R.T
 A,B=hyp(),hyp();I=np.eye(2);J=np.array([[0,1],[-1,0]])
 H=(I-A)@np.linalg.solve(B@A-I,I-B)@J
 check(H,H.T); check(np.linalg.det(H),np.linalg.det(A-I)*np.linalg.det(B-I)/np.linalg.det(B@A-I))
 if np.linalg.det(H)>=0: raise RuntimeError('signature')
 check(abs(np.linalg.det(H)*np.linalg.det(B@A-I))**-.5,abs(np.linalg.det(A-I)*np.linalg.det(B-I))**-.5)
print(json.dumps({'checks':count,'result':'PASS','worst_absolute_error':worst},sort_keys=True))
