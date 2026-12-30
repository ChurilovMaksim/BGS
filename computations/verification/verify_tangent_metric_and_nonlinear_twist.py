"""Nonlinear true diagonal quantum twists, dual Fourier bodies, varying metric coboundaries and flat atoms."""
if not __debug__:raise RuntimeError("normal verification required; optimized Python rejected")
from pathlib import Path
from collections import Counter
import hashlib,math,json,numpy as np
C=Counter();E={};profiles=[];tw=2*np.pi
def ck(k,t):
 if not t:raise AssertionError(k)
 C[k]+=1
def err(k,x,t):
 z=float(np.max(abs(x)));E[k]=max(E.get(k,0),z);ck(k,z<t)
src=(Path(__file__).resolve().parents[2] / 'mathematics' / 'fixed-map' / 'planck_free_propagation_iff_no_measurable_tangent_metric_and_smooth_twists.md')
ck('exact_source_hash',hashlib.sha256(src.read_bytes()).hexdigest()=='d3280d8f14cf03f3869897003780e2ac61a54898004917aaf8df51fb1500be01')
def value(name,x):
 c=np.cos(tw*x);s=np.sin(tw*x)
 if name=='flat-half':return np.maximum(c,0)**3/tw**2
 if name=='asymmetric':return (c+.17*np.sin(2*tw*x+.4))/tw**2
 if name=='cosine':return c/tw**2
 return 0*x+1.23
def curv(name,x):
 c=np.cos(tw*x);s=np.sin(tw*x)
 if name=='flat-half':return np.where(c>0,6*c*s*s-3*c**3,0)
 if name=='asymmetric':return -c-.68*np.sin(2*tw*x+.4)
 if name=='cosine':return -c
 return 0*x
xx=np.arange(65536)/65536
for name in ['asymmetric','cosine','flat-half','constant']:
 for m in [1,3,-4]:
  target=float(np.mean(1/np.sqrt(1+(m*curv(name,xx)/2)**2)))
  for N in [11,27,83,257,773,2053]:
   q=np.arange(N);zz=(q+N//2)%N-N//2
   p=np.exp(-np.pi*(zz[:,None]+N*np.arange(-7,8)[None,:])**2/(2*N)).sum(1)
   adjphi=(np.fft.fft(p)/N).real
   # Directly compute the Weyl displacement transition via one FFT per spatial label.
   v=np.exp(1j*tw*m*N*value(name,q/N));conv=np.fft.ifft(abs(np.fft.fft(p))**2).real
   direct=0;mix=0j
   for a in range(N):
    if p[a]**2<1e-18:continue
    l=v*np.roll(v.conj(),-a)
    pw=abs(np.fft.fft(l)/N)**2
    direct+=p[a]**2*np.dot(pw,conv)/N
    if N<=83:
     for h in range(N):
      mix+=p[a]**2*adjphi[h]**2*np.mean(np.roll(l,-h)*l.conj())
   if N<=83:err('exact_two_Fourier_forms_real_nonlinear_twists',mix-direct,3e-13)
   if N>=773:err('true_finite_to_classical_curvature_profile',direct-target,.0045)
   if N==2053:profiles.append([name,m,float(direct),target])
  if name=='flat-half':
   ck('positive_flat_half_unobstructed_by_iteration',target>=.5)
   if m==1:ck('large_lag_flat_C2_atom',abs(np.mean(1/np.sqrt(1+(1e7*curv(name,xx)/2)**2))-.5)<.004)
  if name in ['cosine','asymmetric'] and m==1:
   ck('zero_curvature_a_e_no_atom',np.mean(1/np.sqrt(1+(1e7*curv(name,xx)/2)**2))<.002)
# Test the dual metric from *physical parallelogram* characteristic functions, not a posited matrix tensor.
# Because all A below are unimodular integer, the transformed fixed Cartesian mesh is another exact lattice;
# extensive truncation is harmless inside the true first-lobe threshold bodies.
h=.025;cx=np.arange(-400,401)*h;dx=np.stack(np.meshgrid(cx,cx,indexing='ij'),axis=-1).reshape(-1,2)
def body(A):
 y=dx@A
 keep=abs(np.sinc(y[:,0])*np.sinc(y[:,1]))>=.5
 v=dx[keep];return v.T@v*h*h,np.count_nonzero(keep)
G,count=body(np.eye(2))
for A in [np.array([[1,k],[0,1]],float) for k in [-4,-2,1,3]]+[np.array([[2,1],[1,1]],float),np.array([[1.,-2],[2,-3]])]:
 J,n=body(A);ck('dual_body_exact_cardinality',n==count)
 err('dual_Fourier_moment_true_metric_equivariance',A.T@J@A-G,2e-13)
 ck('positive_metric_detected',min(np.linalg.eigvalsh(J))>0)
 if np.linalg.norm(A@G@A.T-J)>.1:C['primal_in_place_of_dual_orientation_fails']+=1
# Classical derivative cocycle with strongly varying conjugacies but *positive metric*, no uniform Euclidean bound assumed in the theorem.
B=[np.array([[1.,s],[0,1.]]) for s in [-7,1,4,0,9]];O=[]
for i in range(len(B)):
 t=(i+1)*.43;R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]])
 O.append(np.linalg.inv(B[(i+1)%5])@R@B[i])
for origin in range(5):
 P=np.eye(2)
 for k in range(60):
  metric=B[(origin+k)%5].T@B[(origin+k)%5]
  err('nonconstant_measurable_metric_cocycle_not_pointwise_orthogonal',P.T@metric@P-B[origin].T@B[origin],9e-10)
  P=O[(origin+k)%5]@P
ck('wrong_metric_orientation_witnessed',C['primal_in_place_of_dual_orientation_fails']>=4)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':E,'N2053_fixed_profile':profiles,'scope':'actual nonlinear finite chirps and independent equivariant Fourier bodies; measurable limit and freeness are analytic'},indent=2,sort_keys=True))
