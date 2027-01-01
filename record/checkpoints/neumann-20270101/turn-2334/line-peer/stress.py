import sys,math,json
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
import numpy as np
import mpmath as mp
from fractions import Fraction as F
from scipy.integrate import quad
from scipy.special import zeta
rng=np.random.default_rng(4133873);C={};diag={}
def ck(n,b):C[n]=C.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
# Exact arithmetic all 33 levels, grouped inverses no shape-one singularity.
for n in range(1,34):
 N=41**n;T=5*41**(n-1);h=[(8*(j+1),T//41**j-T//41**(j+1))for j in range(n-1)]+[(8*n,4),(8*n+1,1)];L=(N-1)*sum(F(count,m-1)for m,count in h)/T**2;ck('actual_all_33_grouped_reciprocal',sum(m*q for m,q in h)==N and L<=F(607,525));ck('strict_positive_Julia_Jensen',2/L-1>=F(443,607))
mp.mp.dps=70;L=mp.mpf(607)/525;a=mp.mpf(7)/8;rho=mp.exp(-a);W=mp.mpf('.355');m=1-2*(a*L/(2+a*L)+mp.pi*W/(12*mp.sqrt(3)*a));bound=(m-rho*rho)/(rho*(1-m));ck('n33_cut_exact_high_precision',bound>mp.mpf('.095'));diag['n33_lower_actual_cut']=float(bound)
L=F(607,525);Pi=F(22,7);rh=F(4169,10000);a0=F(7,8);W0=F(355,1000);ml=1-2*(a0*L/(2+a0*L)+Pi*W0/(12*F(1732,1000)*a0));br=(ml-rh**2)/(rh*(1-ml));ck('n33_cut_rational_outward',float(br)>.095 and float(br)<float(bound));ck('n33_mass_threshold',float(br)**2>.009 and float(br)**2/(math.pi**2/6)>.0054)
val=F(443,607)-4*F(22,7)*F(271829,100000)/10000;ck('n32_cut_rational',val>F(726,1000));ck('second_line_Jensen_positive',2*F(726,1000)**2-1>F(54,1000))
# Random inner disk maps with complex Pick center, exact maximal real formula and monotonic |u|².
for r in (.1,.4169,.9):
 for _ in range(200):
  u=rng.uniform(0,.99)*np.exp(2j*np.pi*rng.random());h=np.exp(2j*np.pi*rng.random());G=(u+r*h)/(1+np.conj(u)*r*h);A=u.real;s=abs(u)**2;mx=((1-r*r)*A+r*(1-s))/(1-r*r*s);ck('complex_Pick_disk_max_real',G.real<=mx+1e-12 and mx<=(A+r)/(1+r*A)+1e-12)
# Radial scalar majorant exact over broad x,s (arbitrary displacements). Verify optimal 1/(3sqrt3).
for x in np.geomspace(.0001,10000,75):
 for s in np.r_[0,np.geomspace(.0001,10000,80)]:
  lhs=(1+s*s)/(1+x+s*s)-1/(1+x);ck('radial_displacement_convexity_envelope',lhs<=s/(3*np.sqrt(3))+1e-12);ck('radial_intermediate_fraction',lhs<=x*s/(2*(1+x)**1.5)+1e-12)
# Exact true bare tooth Schur from independent spectral moments, same Haar weights in actual perturbed comparator.
def bcoef(lams,w,K):
 p=np.r_[1,np.sum(w[:,None]*lams[:,None]**np.arange(1,K+1),axis=0)];s=np.zeros(K+1,complex)
 for j in range(1,K+1):s[j]=p[j]-np.dot(s[1:j],p[j-1:0:-1])
 return s
for n in (1,2):
 N=41**n;T=5*41**(n-1);mult=np.full(T,8,int)
 for j in range(1,n):mult[np.arange(T)%41**j==0]+=8
 mult[0]+=1;z0=np.exp(.231j);teeth=z0*np.exp(2j*np.pi*np.arange(T)/T);ll=np.repeat(1/teeth,mult);tooth=np.repeat(np.arange(T),mult);D=N/T
 for rep in range(8):
  w=rng.dirichlet(np.ones(N));wl=np.bincount(tooth,weights=w);b=bcoef(ll,w,2*T);a0=(z0**T*b[T]).real;Lw=np.sum(1/wl)/T**2;ck('actual_bare_Julia_reciprocal',a0>=2/Lw-1-2e-9)
  for W0 in (.00082,.355,1.):
   dx=rng.normal(size=N);dx*=W0/np.mean(abs(dx));lq=ll*np.exp(-2j*np.pi*dx/N);p=bcoef(lq,w,T);err=abs(p[T]-b[T]);ck('same_weights_Schur_single_coefficient_transport',err<=4*np.pi*np.e*np.dot(w,abs(dx))/D+1e-8)
   a=.875;r=np.exp(-a/T);rho=np.exp(-a);z=r*teeth;H=np.sum(w*(1+z[:,None]*lq)/(1-z[:,None]*lq),axis=1);sp=1-2/(1+H);actual=sp.real.mean();Pm=(1+r)/(1-r);st=abs(np.sin(np.pi*dx/N))/np.sinh(a/(2*T));pred=[]
   for j in range(T):
    inds=tooth==j;ws=w[inds]/wl[j];x=Pm*wl[j];pmean=1/(1+x)+np.dot(ws,st[inds])/(3*np.sqrt(3));ck('actual_group_discard_other_positive_teeth',1/(1+H.real[j])<=pmean+2e-10);pred.append(pmean)
   ck('positive_Herglotz_average_radial_lower',actual>=1-2*np.mean(pred)-1e-10)
   # Use actual measured radial mean, not predicted expectation; the Pick step is exact samplewise.
   mm=actual;bb=(mm-rho*rho)/(rho*(1-mm));ck('actual_perturbed_tooth_Pick_step',(z0**T*p[T]).real>=bb-2e-8)
# Reference analytic linear statistic finite exact sums, compact-interior Riemann law and reciprocal law total halves.
for N in (3,17,41,151,511,2201):
 for m in sorted(set([1,2,min(5,N-1),N-1,N,N+1,2*N,7*N])):
  low=max(1,N-m);var=sum(F(j,j+m)for j in range(low,N));c=F(min(m,N))-var
  if m<N:ck('exact_CUE_positive_line_bound',c==sum(F(m,j+m)for j in range(N-m,N)) and c<=F(m*m,N))
  else:ck('one_extra_constant_for_m_ge_N',c==1+sum(F(m,j+m)for j in range(1,N)))
  t=m/N;lim=t*np.log(1+min(t,1/t));err=abs(float(c)/N-lim);ck('CUE_interior_Riemann_bound',err<=3/N);md('Riemann_scaled_error',err*N)
Z=math.pi**2/6
lo=quad(lambda t:np.log1p(t)/(Z*t),0,1,epsabs=1e-12)[0];hi=quad(lambda t:np.log1p(1/t)/(Z*t),1,np.inf,epsabs=1e-12)[0];ck('reciprocal_scale_two_exact_halves',abs(lo-.5)<1e-12 and abs(hi-.5)<1e-12)
for t in np.geomspace(.0001,10000,300):
 f=lambda w:np.log1p(min(w,1/w))/(Z*w);ck('density_reciprocal_jacobian',abs(f(t)-f(1/t)/t**2)<1e-11)
# Relative centered conditional autocorrelation exact toy: nonconstant base coefficients on periodic deterministic orbit, iid marks in disjoint windows.
for M in (17,31,53):
 for shift in range(3,M-3):
  # enumerate two independent local Bernoulli mark windows, centered arbitrary nonlinear tags depending on base.
  v=0.
  for base in range(M):
   z0=(base+1)/M;z1=((base+shift)%M+1)/M
   def w(x,y,z):return z*x+(1-z)*y+x*y/4
   ea=sum(w(x,y,z0)for x in (-1,1)for y in (-1,1))/4;eb=sum(w(x,y,z1)for x in (-1,1)for y in (-1,1))/4
   v+=sum((w(x,y,z0)-ea)*(w(q,r,z1)-eb)for x in (-1,1)for y in (-1,1)for q in (-1,1)for r in (-1,1))/16/M
  ck('disjoint_conditional_relative_correlation_zero',abs(v)<1e-15)
print(json.dumps({'status':'PASS','total':sum(C.values()),'counts':C,'diagnostics':diag,'scope':'Independent exact arithmetic and synthetic true-marked spectral finite controls, not native infinite limit.'},sort_keys=True,indent=2))
