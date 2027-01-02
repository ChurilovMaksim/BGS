import json, math
import numpy as np
from scipy.integrate import quad
rg=np.random.default_rng(20270102)
c1=c2=0;err1=err2=0.;peak=0.
for N in (3,5,9,13):
 for rep in range(3):
  # arbitrary unitary with nontrivial basis; include repeated phases.
  a=rg.normal(size=(N,N))+1j*rg.normal(size=(N,N));q,r=np.linalg.qr(a);q=q*np.exp(-1j*np.angle(np.diag(r)))[None,:]
  th=rg.uniform(-np.pi,np.pi,N)
  if rep==0:th[:N//2]=0
  U=(q*np.exp(1j*th)[None,:])@q.conj().T
  vectors=[np.eye(N,dtype=complex)[:,i] for i in range(N)]
  for m in (1,2,3,5):
   Um=np.linalg.matrix_power(U,m);avg=np.zeros_like(U)
   for v in vectors:
    P=np.outer(v,v.conj());G=sum(np.linalg.matrix_power(U,j)@P@np.linalg.matrix_power(U,m-j) for j in range(m));res=np.zeros_like(U)
    # midpoint symmetric quadrature exactly integrates the PV of any polynomial of degree < grid size.
    K=64
    for phi in 2*np.pi*(np.arange(K)+.5)/K:
     u=np.exp(1j*phi);V=(np.eye(N)+(u-1)*P)@U
     res+=(np.linalg.matrix_power(V,m)-Um)/(2*np.sin(phi/2)**2)*(2*np.pi/K)
    e=float(np.linalg.norm(res+2*np.pi*G)/N)
    if e>1e-10:raise ArithmeticError(('PV',N,m,e))
    err1=max(err1,e);c1+=1;avg+=res/N
   e=float(np.linalg.norm(avg+2*np.pi*m/N*Um)/N)
   if e>1e-10:raise ArithmeticError(('generator',N,m,e))
   err2=max(err2,e);c2+=1
# Exact integrated angle leakage Poisson transport; all spectra give same origin average via shift.
c3=0
for N in (81,1001,10001):
 for time in (.02,.2,1.0,2.0):
  r=math.exp(-2*math.pi*time/N)
  for R,L in ((1,4),(2,8),(3,15),(4,30)):
   # For each of N old eigenangles, use common origin shift; Poisson Y moves its angle.
   a=R/N;b=L/N
   def outlen(y):
    d=(y+np.pi)%(2*np.pi)-np.pi
    inter=sum(max(0.,min(d+s+a,b)-max(d+s-a,-b)) for s in (-2*np.pi,0,2*np.pi))
    return max(0.,2*a-inter)
   # density = (1-r²)/((1-r)²+4r sin²(y/2))/(2π)
   def f(y):return outlen(y)*(1-r*r)/((1-r)**2+4*r*math.sin(y/2)**2)/(2*np.pi)**2
   # support y>L/N-a; integrate on principal half, even symmetry.
   integral=2*N*quad(f,max(0.,b-a),np.pi,points=[min(np.pi,b+a)],epsabs=1e-12,epsrel=1e-8,limit=250)[0]
   ratio=integral/(R*time/L)
   if ratio>20:raise ArithmeticError(('Poisson leakage',N,time,R,L,ratio))
   peak=max(peak,ratio);c3+=1
print(json.dumps(dict(matrix_valued_exact_cot_PV_controls=c1,mean_projector_generator_controls=c2,Poisson_origin_overlap_controls=c3,max_PV_error=err1,max_generator_error=err2,max_leakage_over_R_t_over_L=peak),sort_keys=True,indent=2))
