import sys,math,json
import numpy as np
import scipy,scipy.linalg as la
from fractions import Fraction as F
pi=math.pi
# Complete coherent physical energy (N=41, physical generator has both diagonal and off-diagonal modes).
n=41;i=np.arange(n);x=i[:,None];y=i[None,:];z=np.exp(2j*pi*i/n); M=z[(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n]/np.sqrt(n); A=np.zeros_like(M)
def env(j):return (1-np.real(z[7*j%n]))*(1+np.real(z[j%n]))
A[i,i]=np.real(z[(7*i)%n])+env(i)*(.1+np.imag(z[i])/100)-.1
A[i,(i+1)%n]=(-3-4j)/1000*env(i+pow(2,-1,n));A[(i+1)%n,i]=np.conj(A[i,(i+1)%n]);av,Q=la.eigh(A);U=Q.conj().T@M@Q
ms=np.arange((5*n+3)//4,7*n//4+1);w=16*np.maximum(0,1-4*np.abs(ms/n-1.5))**2;budget=sum(w);B=1.75*(max(av)-min(av))+.01
V0=float(F(60072000,2825761));
def eigen_reference(h):
 ev=la.eigvals(np.exp(1j*h*av/n)[:,None]*U);return float(w@abs(np.mean(ev[None,:]**ms[:,None],axis=1))**2)
def stable_vf(h):
 # Trace-power identity avoids amplification of rounded eigenvalues by large powers.
 V=np.exp(1j*h*av/n)[:,None]*U
 P=np.linalg.matrix_power(V,int(ms[0])); traces=[]
 prev=int(ms[0])
 for m in ms:
  for _ in range(prev,int(m)):P=P@V
  traces.append(np.trace(P)/n);prev=int(m)
 return float(w@abs(np.array(traces))**2)

import os
rows=[]
for h in (0.,.1,-.1,.27,-.27,.75,-.75,1.,-1.,7.,-7.,30.,-30.,48.,-48.):
 V=np.exp(1j*h*av/n)[:,None]*U
 r=stable_vf(h);e=eigen_reference(h);z=float(w@abs(np.array([np.trace(np.linalg.matrix_power(V,int(m)))/n for m in ms]))**2)
 assert abs(r-z)<2e-12 and abs(r-e)<5e-11,(h,r,e,z)
 rows.append(dict(h=h,stable=r,eigen_reference=e,independent_matrix_power=z,eig_abs_error=abs(r-e),power_abs_error=abs(r-z)))
assert abs(stable_vf(0)-V0)<2e-12
print(json.dumps(dict(core=os.environ.get('OPENBLAS_CORETYPE','default'),python=sys.version.split()[0],numpy=np.__version__,scipy=scipy.__version__,exact_V0='60072000/2825761',zero_stable_error=stable_vf(0)-V0,zero_eigen_error=eigen_reference(0)-V0,max_eig_abs_error=max(r['eig_abs_error'] for r in rows),max_power_abs_error=max(r['power_abs_error'] for r in rows),rows=rows),indent=2))
