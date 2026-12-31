import numpy as np
from scipy.linalg import expm
from fractions import Fraction as Q
rng=np.random.default_rng(20261231)
count=0; ratio=0.; tratio=0.
def rand(n):return rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
def damping(n):
 z=rand(n); C=z@z.conj().T; C/=np.linalg.norm(C,2); vals,vec=np.linalg.eigh(C); D=(vec*np.sqrt(np.maximum(vals,0)))@vec.conj().T
 return C,D
for n in (3,7,17):
 for L in (1,3,20,100):
  for pmax in (1.,.5,.1,.001):
   for trial in range(5):
    z=rand(n); K=expm(1j*(z+z.conj().T)/2)
    if trial%2: K=K@np.diag(rng.uniform(.8,1,size=n))
    I=np.eye(n); F=[];G=[]; slots={}
    for t in range(L):
     for damp in (True,False,True):
      if damp:
       C,D=damping(n); p=pmax*rng.choice([0.,.2,.7,1.]); R=I-p*C
       slots[len(F)]=(C,D,p); F.append(R);G.append(I)
      else:F.append(K);G.append(K)
    A=rand(n);B=rand(n);x=A.conj().T.copy();y=x.copy(); XX=YY=EE=0.; right=[None]*(len(F)+1);right[-1]=B.copy()
    for j in range(len(F)-1,-1,-1):right[j]=G[j]@right[j+1]
    ZZ=0.
    for j,(f,g) in enumerate(zip(F,G)):
     e=y-x
     if j in slots:
      C,D,p=slots[j];xx=np.linalg.norm(D@x,'fro')**2;yy=np.linalg.norm(D@y,'fro')**2;ee=np.linalg.norm(D@e,'fro')**2
      XX+=p*xx;YY+=p*yy;EE+=p*ee;ZZ+=p*np.linalg.norm(D@right[j+1],'fro')**2
      e1=f.conj().T@y-g.conj().T@x; delta=np.linalg.norm(e1,'fro')**2-np.linalg.norm(e,'fro')**2
      assert delta<=p*(xx-(1-p)*yy-ee)+1e-8
     x=g.conj().T@x;y=f.conj().T@y
    assert EE+(1-pmax)*YY<=XX+1e-7
    coeff=2/(2-pmax); assert YY<=coeff**2*XX+1e-7
    if XX:ratio=max(ratio,YY/XX)
    traceerr=abs(np.trace(y.conj().T@B)-np.trace(x.conj().T@B));bound=coeff*np.sqrt(XX*ZZ)
    assert traceerr<=bound+1e-7
    if bound:tratio=max(tratio,traceerr/bound)
    count+=1
sc=0
for p in (Q(i,12) for i in range(13)):
 for x in (Q(i,5) for i in range(-10,11)):
  for y in (Q(j,5) for j in range(-10,11)):
   for c in (Q(k,7) for k in range(8)):
    e=y-x; ep=e-p*c*y
    assert ep**2-e**2==p*c*(x*x-y*y-e*e)+p*p*c*c*y*y
    assert ep**2-e**2<=p*c*(x*x-(1-p)*y*y-e*e);sc+=1
print('PASS variable positive damping/passivity/signed telescope',count,'max ratio Y²/X²',ratio,'max trace ratio',tratio)
print('PASS exact fractional scalar decrement controls',sc)
