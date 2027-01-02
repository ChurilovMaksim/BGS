import numpy as np,json
from itertools import product
from fractions import Fraction as Q
rng=np.random.default_rng(20270102)
cnt=dict(multivar=0,synchronized=0,tower=0,deriv_parseval=0,interference=0)
err=dict(multivar=0.,synchronized=0.,deriv_parseval=0.)
for N in (5,8,11):
 r=2;d=N-r
 U=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))[0]
 A=U[:d,:d];B=U[:d,d:];C=U[d:,:d];D=U[d:,d:]
 R=[np.zeros((r,r),complex),D]
 X=B.copy()
 # robust finite approximation; ensure return tail small
 for n in range(2,500):
    R.append(C@X);X=A@X
    if np.linalg.norm(X)<1e-10:break
 def qenergy(F):return sum(np.linalg.norm(x)**2/r for x in F)
 for q in (1,2,3):
    # total product norm^2 via recursive channel
    H=np.eye(r,dtype=complex)
    for _ in range(q):H=sum(x.conj().T@H@x for x in R)
    e=abs(np.trace(H)/r-1);err['multivar']=max(err['multivar'],e);cnt['multivar']+=1
    if e>1e-8:raise ValueError('multivar')
    W=np.array([np.eye(r,dtype=complex)])
    for _ in range(q):
      Z=np.zeros((len(W)+len(R)-1,r,r),complex)
      for j,x in enumerate(R):
       Z[j:j+len(W)]+=W@x
      W=Z
    e=abs(qenergy(W)-1);err['synchronized']=max(err['synchronized'],e);cnt['synchronized']+=1
    if e>1e-8:raise ValueError('synchronized')
    # matrix derivative Parseval exact discrete quadrature with enough grid
    a=Q(r,N);alpha=float(a)/q
    F=(alpha*np.arange(len(W))-1)[:,None,None]*W
    d1=qenergy(F)
    vals=np.fft.fft(F,n=2*len(W),axis=0)
    d2=np.sum(abs(vals)**2)/(len(vals)*r)
    e=abs(d1-d2);err['deriv_parseval']=max(err['deriv_parseval'],e);cnt['deriv_parseval']+=1
    if e>1e-8:raise ValueError('parseval')
    if q==2:
       # individual tuple terms do NOT have same m-energy as synchronized sum in general
       m=3;individual=(np.linalg.norm(R[1]@R[2])**2+np.linalg.norm(R[2]@R[1])**2)/r
       sync=np.linalg.norm(W[m])**2/r
       if abs(individual-sync)<1e-10:raise ValueError('missing interference adversary')
       cnt['interference']+=1
# Exact cyclic shift tower: one term per starting site, synchronized clock same itinerary measure.
for gaps in product((1,2,4),repeat=4):
 r=len(gaps)
 for q in (1,2,3,7):
   mult={}
   sync={}
   for j in range(r):
      itinerary=tuple(gaps[(j+i)%r] for i in range(q));m=sum(itinerary)
      mult[itinerary]=mult.get(itinerary,Q(0))+Q(1,r)
      sync[m]=sync.get(m,Q(0))+Q(1,r)
   check={}
   for it,p in mult.items():check[sum(it)]=check.get(sum(it),Q(0))+p
   if check!=sync or sum(sync.values())!=1:raise ValueError('tower')
   cnt['tower']+=1
print(json.dumps(dict(counts=cnt,max_errors={k:format(v,'.9e') for k,v in err.items()}),sort_keys=True))
