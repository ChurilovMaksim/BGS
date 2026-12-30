import sys, math
import numpy as np
import scipy, scipy.linalg as la
from fractions import Fraction as F
pi=math.pi
# Complete coherent physical energy (N=41, physical generator has both diagonal and off-diagonal modes).
n=41;i=np.arange(n);x=i[:,None];y=i[None,:];z=np.exp(2j*pi*i/n); M=z[(-pow(8,-1,n)*(3*x*x-2*x*y+3*y*y))%n]/np.sqrt(n); A=np.zeros_like(M)
def env(j):return (1-np.real(z[7*j%n]))*(1+np.real(z[j%n]))
A[i,i]=np.real(z[(7*i)%n])+env(i)*(.1+np.imag(z[i])/100)-.1
A[i,(i+1)%n]=(-3-4j)/1000*env(i+pow(2,-1,n));A[(i+1)%n,i]=np.conj(A[i,(i+1)%n]);av,Q=la.eigh(A);U=Q.conj().T@M@Q
ms=np.arange((5*n+3)//4,7*n//4+1);w=16*np.maximum(0,1-4*np.abs(ms/n-1.5))**2;budget=sum(w);B=1.75*(max(av)-min(av))+.01
V0=float(F(60072000,2825761));
def vf(h):
 ev=la.eigvals(np.exp(1j*h*av/n)[:,None]*U);return float(w@abs(np.mean(ev[None,:]**ms[:,None],axis=1))**2)
V=vf(0); p=np.eye(n,dtype=complex);vals=[]
for m in range(1,int(ms[-1])+1):
 p=p@M
 if m in ms: vals.append(np.trace(p)/n)
Vdirect=float(w@abs(np.array(vals))**2)
print(dict(python=sys.version.split()[0],numpy=np.__version__,scipy=scipy.__version__,V0=V0,V_eig=V,eig_error=V-V0,V_matrix_power=Vdirect,power_error=Vdirect-V0))
