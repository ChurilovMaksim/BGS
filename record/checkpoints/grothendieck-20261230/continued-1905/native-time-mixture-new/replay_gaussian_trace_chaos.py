import numpy as np
from scipy.linalg import expm, expm_frechet
rng=np.random.default_rng(20261230);checks=0;worst=0
for n in [2,3,5,7]:
 E=[]
 for i in range(n):
  a=np.zeros((n,n),complex);a[i,i]=1;E.append(a)
 for i in range(n):
  for j in range(i+1,n):
   a=np.zeros((n,n),complex);a[i,j]=a[j,i]=1/np.sqrt(2);E.append(a)
   a=np.zeros((n,n),complex);a[i,j]=1j/np.sqrt(2);a[j,i]=-1j/np.sqrt(2);E.append(a)
 E=np.array(E)
 for _ in range(5):
  H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));H=(H+H.conj().T)*.03
  U=np.diag(np.exp(1j*rng.uniform(-np.pi,np.pi,n)));V=expm(1j*H)@U
  for m in [2,3,5,8]:
   K=[]
   for j in range(m):
    Vj=np.linalg.matrix_power(V,j);Vmj=np.linalg.matrix_power(V,m-j)
    K.append(np.array([[np.trace(A@Vj@B@Vmj) for B in E] for A in E]))
   for j in range(m):
    for k in range(m):
     target=abs(np.trace(np.linalg.matrix_power(V,j-k)))**2
     assert abs(np.vdot(K[k],K[j])-target)<1e-8;checks+=1
   # exact gradient via Frechet derivative
   grad=np.array([m*np.trace(expm_frechet(1j*H,1j*A,compute_expm=False)@U@np.linalg.matrix_power(V,m-1)) for A in E])
   R=(abs(grad)**2).sum()/(m*m*n);assert R<=1+1e-10
   assert R>=1-2*np.linalg.norm(H,2)**2-1e-10
   worst=max(worst,1-R)
print({'tensor_cross_checks':checks,'max_relative_gradient_loss':worst})
