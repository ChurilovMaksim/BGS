"""Independent bare-metaplectic and arbitrary finite quantum-commutator checks; no asymptotic inference."""
import numpy as np
from math import pi, exp, sqrt
from itertools import product
from scipy.linalg import expm
def need(test,msg):
 if not test: raise RuntimeError(msg)
S=np.array([[3,4],[2,3]],dtype=int); J=np.array([[0,1],[-1,0]],dtype=int)
symplectic=0
for m in range(0,6):
 A=np.linalg.matrix_power(S,m)
 Ai=np.array([[A[1,1],-A[0,1]],[-A[1,0],A[0,0]]])
 for d,t in product(product(range(-3,4),repeat=2),product(range(-3,4),repeat=2)):
  need(sum(np.array(d)*(A@J@t))==-sum(np.array(t)*(Ai@J@d)),"reciprocal tangent sign")
  symplectic+=1
gauss=0
for n in [149,257,509]:
 grid=np.arange(n);D1,D2=np.meshgrid(grid,grid,indexing='ij')
 for r in [n**.42,sqrt(n),n**.58]:
  s=n/r
  gr=sum(np.exp(-pi*((grid+j*n)/r)**2/2) for j in range(-4,5))
  G=np.outer(gr,gr)
  # 2D reciprocal DFT with coefficient 2/s², not e.g. 1/s².
  gs=sum(np.exp(-2*pi*((grid+j*n)/s)**2) for j in range(-4,5))
  coeff=(2/s**2)*np.outer(gs,gs)
  need(np.max(abs(np.fft.fft2(G)/n**2-coeff))<1.e-12,"Gaussian DFT")
  for m in [0,1,-1]:
   A=np.rint(np.linalg.matrix_power(S,m)).astype(int)
   val=np.sum(G*G[(A[0,0]*D1+A[0,1]*D2)%n,(A[1,0]*D1+A[1,1]*D2)%n])/r**2
   correct=2/np.sqrt(np.linalg.det(np.eye(2)+A@A.T))
   need(abs(val-correct)<1e-4,"bare positive tangent integral")
   gauss+=1
rng=np.random.default_rng(51562); q=0; wrong=0
for n in [3,5,7,9]:
 A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
 U=expm(1j*(A+A.conj().T)/np.sqrt(n))
 for _ in range(30):
  d,t=rng.integers(0,n,(2,2))
  def W(d):
   p,v=d
   return np.diag(np.exp(2j*pi*(v*np.arange(n)+p*v/2)/n))@np.roll(np.eye(n),-p,axis=0)
  D,T=W(d),W(t); V=U@D@U.conj().T; E=U.conj().T@T@U
  z=np.trace(V.conj().T@T@V@T.conj().T)/n
  zp=np.trace(E.conj().T@D@E@D.conj().T)/n
  need(abs(z-zp.conjugate())<1.e-12,"conjugate cyclic match")
  wrong+=abs(z-zp)>.01; q+=1
need(wrong>15,"untested sign")
alias=0
for N,M in product(range(3,27,2),repeat=2):
 from math import lcm
 L=lcm(N,M)
 for u,v in product(range(-2,3),repeat=2):
  for d1,d2 in ((1,2),(-3,0),(2,-1)):
   fac=(L//N-L//M)*(u*d2+v*d1+L*u*v)
   need(fac%2==0,"odd-pair integer alias")
   alias+=1
print("PASS",symplectic,"exact signed tangent tests",gauss,"two-ended bare/DFT controls",q,"complex-word conjugations",wrong,"wrong-sign witnesses",alias,"alias parity checks")
