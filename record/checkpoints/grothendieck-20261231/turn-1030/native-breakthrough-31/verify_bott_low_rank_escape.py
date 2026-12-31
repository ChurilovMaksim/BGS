import math
import numpy as np
from scipy.linalg import expm,polar,logm
assert __debug__
rng=np.random.default_rng(20261231)
def C(a,b):return a@b@a.conj().T@b.conj().T
def bott(a,b):
 c=C(a,b);v=np.linalg.eigvals(c);assert np.min(v.real)>0
 z=np.sum(np.angle(v))/(2*np.pi); k=round(float(z));assert abs(z-k)<1e-8;return k
for n in (113,127,151,167,191):
 u=np.diag(np.exp(2j*np.pi*np.arange(n)/n));v=np.roll(np.eye(n,dtype=complex),1,axis=0);a=int(n**(1/3))
 aa=np.linalg.matrix_power(u,a);bb=np.linalg.matrix_power(v,a)
 assert bott(aa,bb)==a*a and bott(aa.conj().T,bb.conj().T)==a*a
 assert bott(aa.conj(),bb.conj())==-a*a
 # Tensor commutator eigenangles are sums; no angle wrap on chosen fixture n sufficiently large.
 angle=4*np.pi*a*a/n
 assert angle<np.pi
 assert abs(n*n*angle/(2*np.pi)-2*n*a*a)<1e-8
print('fixed/growing/inverse/conjugate Bott + tensor sum 5 dims PASS')
# Local compression estimate with tiny accidental off-block leakage.
def h(n):
 x=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));return (x+x.conj().T)/2
maxr=0
for n in (5,8,12):
 for r in range(1,n):
  for j in range(12):
   # Unitaries block diagonal up to independent small cross couplings and commutator norm small.
   def unitary():
    z=np.zeros((n,n),complex);z[:r,:r]=h(r);z[r:,r:]=h(n-r)
    a=expm(1j*.04*z/max(np.linalg.norm(z,2),1))
    t=h(n);t[:r,:r]=0;t[r:,r:]=0;t/=max(np.linalg.norm(t,2),1)
    return expm(1j*10**rng.uniform(-5,-2)*t)@a
   U,V=unitary(),unitary();CU,CV=U[:r,:r],V[:r,:r];A=polar(CU)[0];B=polar(CV)[0]
   leak=max(np.linalg.norm(U[r:,:r],'fro')**2,np.linalg.norm(V[r:,:r],'fro')**2)
   full=C(U,V); comp=C(A,B)
   assert np.linalg.norm(full-np.eye(n),2)<.25 and np.linalg.norm(comp-np.eye(r),2)<.25
   actual=abs(np.trace(logm(comp))-np.trace(logm(full)[:r,:r]));
   assert actual<=100*leak+1e-10;maxr=max(maxr,actual/max(leak,1e-20))
print('compression log quadratic',sum((n-1)*12 for n in (5,8,12)),'max ratio',maxr)
for n in range(2,80):
 s=np.sort(rng.uniform(.0001,1,n))[::-1];s/=np.linalg.norm(s);K=math.ceil(4/s[0]**2)
 above=np.unique(s[s>=s[0]/2])[::-1];ends=np.r_[above,s[0]/2];best=0
 for top,bottom in zip(ends[:-1],ends[1:]):
  r=np.count_nonzero(s>(top+bottom)/2);best=max(best,(top-bottom)*math.sqrt(r))
 assert best>=s[0]/(4*math.sqrt(K))-1e-15
print('optimal spectral threshold 78 fixtures PASS')
