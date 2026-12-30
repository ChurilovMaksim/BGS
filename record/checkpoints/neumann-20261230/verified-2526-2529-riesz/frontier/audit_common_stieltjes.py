if not __debug__: raise RuntimeError("normal verification required; optimized Python rejected")
from pathlib import Path
import math,hashlib,json
import numpy as np
from scipy.special import comb
root=Path(__file__).resolve().parents[1]
src=root/'spectral62/native_common_time_uniform_regularization_stieltjes.md'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='7b52779341081ed1b7d6d7e387919aeab8e76f2d203182e8d921e7de01a7d927'
rng=np.random.default_rng(8153243); counts={}; worst=0.; strict=0
def check(key,b):
 if not b: raise AssertionError(key)
 counts[key]=counts.get(key,0)+1
def series(lam,a,p):
 r=np.exp(-a/len(lam)); c=np.array([1.],complex)
 for z in lam:
  f=np.empty(p+1,complex); f[0]=r
  f[1:]=-(1-r*r)*z*(r*z)**np.arange(p)
  c=np.convolve(c,f)[:p+1]
 return c
def normQ(lam,th):
 n=len(lam);out=sur=H=0.
 for p in range(1,2*n):
  u=p/n; w=max(0,1-abs(u-1)/.8)
  if not w: continue
  a=th*u/2;c=series(lam,a,p);q=w*abs(c[p])**2/(2*n*np.sinh(a/n))**2
  s=w*(u-np.sum((u-np.arange(p)/n)*abs(c[:p])**2))/n
  H+=w*min(u,1)/n;sur+=s;out+=q
 return out,sur,H
for n in (3,7,11):
 for kind in ('all_repeated','lattice','clustered'):
  ang={'all_repeated':np.zeros(n),'lattice':np.arange(n)*2*np.pi/n,
       'clustered':rng.choice([0.,.11,1.43,2.77],n)+rng.normal(0,.01,n)}[kind];lam=np.exp(1j*ang)
  T=1024; phase=np.exp(2j*np.pi*np.arange(T)/T); A=3.0
  for a in (0.,.64):
   def C(x):
    z=(np.exp(-np.asanyarray(x)/n)*phase)[:,None]*lam
    if not a:
     v=z*np.exp(-A/n);return np.mean((1+v)/(1-v),axis=1)
    return 1+(n/a)*np.mean(np.log(1-z*np.exp(-(A+a)/n))-np.log(1-z*np.exp(-(A-a)/n)),axis=1)
   def X(b,k):
    lo=np.full(T,b);hi=lo+k*(1+3*n/(A-abs(a)))+1
    for _ in range(48):
     mid=(hi+lo)/2;neg=(mid-b-k*C(mid).real)<0
     lo=np.where(neg,mid,lo);hi=np.where(neg,hi,mid)
    return (hi+lo)/2
   cc=C(0.);inds=np.arange(1,8*n+45)
   for k in (.55,.9):
    coef=np.fft.fft(np.exp(-k*inds[:,None]*cc/n),axis=1)[np.arange(len(inds)),inds]/T
    for b in (.23,1.,2.8):
     x=X(b,k);xx=X(2*b,2*k)
     check("integrated_angular_root_no_uniform_intensity", b-2e-14<=np.mean(x)<=b+k+2e-13)
     check("actual_all_mode_Laplace_identity", abs(sum(n/inds*abs(coef)**2*np.exp(-2*b*inds/n))-2*(b+k-np.mean(x)))<2e-11)
     for dh in (1e-4,.07,.45):
      xp=X(b,k+dh); scal=X((1+dh/k)*b,k+dh); d=xp-x
      check("all_angle_stieltjes_concave_inverse", np.max(scal**2-x**2-(dh/k)*(xx**2-x**2))<1e-10)
      check("separate_parameter_monotonicity",d.min()>-3e-13 and np.max(xp-scal)<3e-13)
      check("pointwise_moving_root_Holder",np.max(d-math.sqrt(dh/k)*xx)<1e-10)
      check("area_modulus_at_true_normalization", abs(2*(dh-np.mean(d)))<=2*dh+4*(b+k)*math.sqrt(dh/k)+1e-12)
      worst=max(worst,float(np.max(d/xx/math.sqrt(dh/k))))
     strict+=int(np.min(x-(b+k))<-.015)
  for th in (.7,1.,1.01,2.,5.,12.):
   q,s,H=normQ(lam,th)
   check("exact_finite_moving_Blaschke_Green_survival",q>=0 and -.00000001<=s<=H+1e-10)
   if th==1.: Q=q
   if th==1.01:check("genuine_small_time_modulus_numeric", abs(q-Q)<.13)
  for theta in (4.,12.):
   nodes,ws=np.polynomial.legendre.leggauss(36)
   total=theta/2*sum(w*normQ(lam,(1.5+x/2)*theta)[0] for x,w in zip(nodes,ws))
   # Use the per-clock reciprocal change of variable independent of the radial root/energy computation.
   upper=0
   for p in range(1,2*n):
    u=p/n; w=max(0,1-abs(u-1)/.8)
    if w:
     B=(1.5+nodes*.5)*theta*u
     upper+=theta*w/2*sum(wq*abs(series(lam,b0/2,p)[p])**2/b0**2 for b0,wq in zip(B,ws))
   check("actual_clock_specific_integral_to_mass_one", total<=upper+1e-10 and upper<=25/theta)
for L in (3,7,12,16,24):
 for J in (2,4,8):
  x=np.arange(L+1)/L; vals=np.maximum(0,1-J*abs(x-.71));grid=np.linspace(0,1,1001)
  bvals=sum(vals[i]*comb(L,i)*grid**i*(1-grid)**(L-i) for i in range(L+1))
  check("actual_Bernstein_uniform_and_three_power_coefficients",np.max(abs(bvals-np.maximum(0,1-J*abs(grid-.71))))<=J/(2*np.sqrt(L))+1e-12 and sum(abs(vals[i])*comb(L,i)*2**(L-i) for i in range(L+1))<=3**L)
check("pointwise_x_need_not_be_b_plus_k",strict>5)
print(json.dumps(dict(source_sha256=hashlib.sha256(src.read_bytes()).hexdigest(),status="PASS",checks=counts,total=sum(counts.values()),max_pointwise_ratio=worst,strict_nonconstant_angles=strict),indent=2,sort_keys=True))
