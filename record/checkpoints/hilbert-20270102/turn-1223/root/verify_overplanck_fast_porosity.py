"""Finite fine-fibre deletion, actual bandlimited restriction and endpoint checks."""
import math,json,sys
from fractions import Fraction
import numpy as np
rng=np.random.default_rng(20270102); counts={};maxima={}
def check(label,error,tol=0.0):
 e=float(abs(error))
 if not math.isfinite(e) or e>tol:raise RuntimeError(f"{label}:{e}>{tol}")
 counts[label]=counts.get(label,0)+1; maxima[label]=max(e,maxima.get(label,0))
for M in range(3,60):
 for J in range(1,70):
  density=Fraction((M-1)**J,M**J)
  check("exact_fine_density",density-(1-Fraction(1,M))**J)
  gamma=-math.log(1-1/M)/math.log(M)
  check("fine_density_power",float(density)-math.exp(-gamma*J*math.log(M)),1e-14)
# Discrete bandlimited reproduction on torus: frequencies |k|≤B.
# V_B=2 F_{2B}-F_B has Fourier coefficient 1 for |k|≤B, with l1 bounded.
for B in [3,5,9]:
 for radix in [3,4,5]:
  for J in [2,3,4]:
   M=2*B*radix**J
   ix=np.arange(M)
   keep=np.ones(M,dtype=bool); digits=ix%(radix**J)
   for j in range(J):keep&=((digits//(radix**j))%radix)!=1
   kval=np.arange(-B,B+1)
   grid=2*np.pi*ix/M
   E=np.exp(1j*grid[:,None]*kval[None,:])/np.sqrt(M)
   op=np.linalg.svd(E[keep],compute_uv=False)[0]**2
   density=(1-1/radix)**J
   # Direct numerical convolution majorant for the same trigonometric reproducer.
   def F(n):
    z=np.arange(-(n-1),n); c=1-np.abs(z)/n
    return np.exp(1j*grid[:,None]*z[None,:])@c
   ker=np.abs(2*F(2*B)-F(B))/M
   k1=np.sum(ker); sums=np.fft.ifft(np.fft.fft(keep.astype(float))*np.fft.fft(ker)).real
   check("actual_reproducing_kernel_bound",max(0,op-k1*np.max(sums)),2e-10)
   check("periodic_exact_density",np.mean(keep)-density,1e-14)
# Endpoint singular-pivot fixed mass: Fourier swap with gaussian widths h and 1.
# For normalized gaussian amplitude probability, output variance 1/2 times rescaled width^-2.
for h in [1e-2,1e-5,1e-10]:
 for gamma in [.03,.1,.4]:
  for d in [2,3,5]:
   A=np.eye(d);A[0,0]=A[1,1]=0;A[0,1]=A[1,0]=1
   C=np.linalg.inv(A).T@np.diag([.5]+[h*h/2]*(d-1))@np.linalg.inv(A)
   from scipy.special import erf
   probability=np.prod(erf(np.array([gamma*h]+[1.]*(d-1))/np.sqrt(2*np.diag(C))))
   if not (probability>.001):raise RuntimeError("fixed endpoint positive mass failed")
   counts["endpoint_singular_pivot_positive_mass"]=counts.get("endpoint_singular_pivot_positive_mass",0)+1
# Cofactor / Poisson-bracket invariance kernels for companion rider.
for d in range(2,10):
 for rep in range(60):
  A=4*np.eye(d)+rng.normal(size=(d,d));a=np.linalg.inv(A)
  check("actual_poisson_cofactor",a[0,0]-np.linalg.det(A[1:,1:])/np.linalg.det(A),2e-10)
  W=np.block([[np.zeros((d,d)),A],[-A.T,np.zeros((d,d))]])
  Winv=np.linalg.inv(W)
  check("actual_symplectic_inverse",Winv[0,d]+a[0,0],2e-10)
if "--bad" in sys.argv:check("intentional_refusal",1)
print(json.dumps({"total":sum(counts.values()),"counts":counts,"max_error":maxima,"status":"PASS"},indent=2,sort_keys=True))
