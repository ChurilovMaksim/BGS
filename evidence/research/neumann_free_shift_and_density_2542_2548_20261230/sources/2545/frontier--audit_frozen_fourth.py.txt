"""Independent fourth-direction cubature and double Weyl contraction checks (no simulation)."""
import math,json,itertools
from collections import Counter
import numpy as np
rng=np.random.default_rng(5150);C=Counter();M={}
def ck(k,v):
 if not v:raise ArithmeticError(k)
 C[k]+=1
def peak(k,v):M[k]=max(M.get(k,0.),float(v))
def gram(n):
 x=np.arange(n); g=sum(np.exp(-np.pi*(x+k*n)**2/n) for k in range(-4,5)); g/=np.linalg.norm(g);lab=[(a,b) for a in range(n) for b in range(n)]
 W=np.array([np.diag(np.exp(2j*np.pi*a*x/n))@np.roll(np.eye(n),b,axis=0) for a,b in lab])
 q=abs(np.array([np.vdot(g,w@g) for w in W]))**4;q[0]=0
 T=lambda V:sum(x*(w@V@w.conj().T) for w,x in zip(W,q))/n
 b=np.array([np.vdot(w,T(w))/n for w in W]);v=[]
 for ind,(a,bb) in enumerate(lab):
  if ind==0 or ind>((-a)%n)*n+((-bb)%n):continue
  w=W[ind];v+=[np.sqrt(q[ind]/(2*n))*(w+w.conj().T),np.sqrt(q[ind]/(2*n))*(w-w.conj().T)/1j]
 return lab,W,q,T,b,np.array(v)
for n in (3,5,7):
 lab,W,q,T,b,G=gram(n);sig=q.sum()/n
 ck('negative-centered-convolution-scalar',(b.real<0).any())
 A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); U=np.linalg.qr(A)[0]
 centres=np.arange(n);four=np.exp(2j*np.pi*np.outer(centres,centres)/n)/np.sqrt(n)
 for U0 in [U,four,np.diag(np.exp(1j*rng.uniform(-2,2,n)))]:
  for m in (-13,0,1,7):
   V=np.linalg.matrix_power(U0,m); lg=V@W@V.conj().T
   L=np.einsum('eij,dij->ed',W.conj(),lg)/n
   D=np.dot(b,abs(L)**2@q)/n;X=T(V)@V.conj().T
   form=D+2*np.trace(X@X).real/n; FF=np.vdot(X,X).real/n
   def direct(H):
    Y=V@H@V.conj().T;P=H@Y;return np.trace(P@P,axis1=-2,axis2=-1).real/n
   # Direct signed degree-four cubature exactly reproducing E G_i^4=3, E G_i^2 G_j^2=1.
   ax=direct(G);value=3*np.sum(ax);mixed=0
   for i in range(len(G)-1):
    mplus=direct(G[i]+G[i+1:]);mminus=direct(G[i]-G[i+1:])
    value+=float(np.sum((mplus+mminus)/2-ax[i]-ax[i+1:]));mixed+=2*len(mplus)
   err=abs(value-form);peak('direct-quartic-vs-three-Wick',err)
   ck('explicit-degree-four-signed-cubature',err<9e-13)
   C['genuine-same-field-directions']+=mixed+len(G)
   if m!=0 and abs(2*np.trace(X@X).real/n)>.005:ck('independent-dates-wrong-contraction',abs(value-D)>.0049)
   check=0.
   for i,(a,bb) in enumerate(lab):
    ak=sum(q[(u*n+z)]*q[((u+a)%n)*n+(z+bb)%n] for u,z in lab)/n**2
    check+=ak*np.vdot(W[i],V.conj().T@W[i]@V).real/n
   peak('F-positivity-correlation',abs(check-FF));ck('positive-spectral-F-vs-direct-norm',abs(check-FF)<1e-13 and abs(np.trace(X@X))/n<=FF+1e-13)
   if m==0: ck('same-date-fourth-has-all-pairings',abs(form-(D+2*sig**2))<2e-13)
   for i in (0,1,n):
    h=G[i];v=V@h@V.conj().T
    v1=np.vdot(h@v-v@h,h@v-v@h).real/n
    v2=2*np.trace(h@h@v@v).real/n-2*np.trace(h@v@h@v).real/n
    ck('true-commutator-real-trace',abs(v1-v2)<1e-14)
# Exact aperiodic atomic positive pair law; shift weights versus uniform Fourier sample mean.
for n in (5,13,39):
 al=rng.uniform(-np.pi,np.pi,n);p=rng.dirichlet(np.ones(n));nu=p*np.exp(1j*rng.uniform(-np.pi,np.pi,n))
 for A in (-331,-2,0,17,125):
  for T in (1,2,3,7,11,80):
   m=np.arange(A+1,A+T+1);center=(int(m[0])+int(m[-1]))//2;L=2*T+2
   f=np.exp(1j*m[:,None]*al)@nu;diff=al[:,None]-al[None,:]
   k=np.arange(-(L-1),L);wt=1-abs(k)/L
   trg=(wt*np.abs(np.exp(1j*(k+center)[:,None]*al)@nu)**2).sum()
   Fe=np.abs(np.exp(1j*np.arange(L)[:,None,None]*diff).sum(axis=0))**2/L
   chk=(nu[:,None]*nu.conj()[None,:]*np.exp(1j*center*diff)*Fe).sum()
   ck('shift-after-sampling-true-pair-majorant',abs(chk-trg)<1e-11 and np.sum(abs(f)**2)<=2*trg+1e-12)
# Independent direct covariance determinant integral of the two reciprocal Gaussians.
for lam in (1.,1.4,2.,5.,12.):
 d=np.diag([lam,1/lam]);Q=np.eye(2)*2+d@d.T/2
 ck('actual-tangent-gaussian-anisotropy',abs(1/(2*np.sqrt(np.linalg.det(Q)))-1/np.sqrt(17+4*(lam**2+lam**-2)))<1e-12)
print(json.dumps({'source':'06a448b2279b739ec5efa0dc3cce5c7e32042ee1557c4b86bb2396df5626df29','counts':dict(C),'residuals':M,'scope':'fully deterministic independent true Hermitian Gabor quartic and positive-measure finite algebra, not a proof of long-time asymptotics'},indent=2,sort_keys=True))
