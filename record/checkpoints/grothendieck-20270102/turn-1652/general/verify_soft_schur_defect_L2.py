import numpy as np, json, math
from scipy.linalg import schur
R=np.random.default_rng(2027)
def require(c):
    if not c:raise RuntimeError('failed')
counts={'schur_defect':0,'count_bound':0,'scalar_cusp':0,'cluster_L2':0}
for n in [2,3,6,12]:
 for _ in range(50):
  U=np.linalg.qr(R.normal(size=(n,n))+1j*R.normal(size=(n,n)))[0]
  C=U@np.diag(R.random(n))@U.conj().T
  X=R.normal(size=(n,n))+1j*R.normal(size=(n,n));H=(X+X.conj().T)*10
  K=np.eye(n)-C+1j*H;T,Z=schur(K,output='complex'); Cp=Z.conj().T@C@Z; Hp=Z.conj().T@H@Z
  y=T.diagonal().imag;r=np.trace(C).real
  off=Hp-np.diag(y)
  require(np.linalg.norm(off)**2<=r+1e-8 and abs(np.linalg.norm(off)**2-(np.linalg.norm(Cp-np.diag(Cp.diagonal()))**2))<1e-8)
  h=np.linalg.eigvalsh(H);require(np.sum((h-np.sort(y))**2)<=r+1e-8);counts['schur_defect']+=1
  for t in [4.,8.,12.,20.,40.]:
   require(np.count_nonzero(abs(T.diagonal())>=t)<=np.count_nonzero(abs(h)>=t/2)+7*r/(t*t)+1e-9);counts['count_bound']+=1
for a in [.5,.1,.03,.001]:
 for t in np.linspace(-np.pi,np.pi,1001):
  s=a*np.exp(1j*t)/(1-(1-a)*np.exp(1j*t));rho=abs(s);psi=np.angle(s)
  require(abs((1-rho)*((2-a)*rho+a)-2*(1-a)*rho*(1-np.cos(psi)))<1e-10)
  require(1-rho>=.05*np.sin(psi/2)**2-1e-12);counts['scalar_cusp']+=1
# Test pointwise coherent cluster contribution at exact selected arcs, no quadrature claim.
for b,d,a in [(9,100,.1),(17,1000,.1),(41,10000,.05)]:
 N=b*d;k=round(a*N);angles=np.concatenate([2*np.pi*l/b+np.linspace(0,N**-3,d) for l in range(b)])
 for theta in [-.1*a/np.sqrt(k),0,.1*a/np.sqrt(k)]:
  w=np.exp(1j*(angles-theta));s=a*w/(1-(1-a)*w)
  require(abs(np.sum(s**k))>=.8*d);counts['cluster_L2']+=1
print(json.dumps(counts,sort_keys=True))
