if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite complex-saddle, remote-cluster, signed Fourier necessity and root-gradient controls."""
import math, json, cmath
from collections import Counter
import numpy as np
C=Counter();E=Counter()
def ok(k,v):
    if not v:raise RuntimeError(k)
    C[k]+=1
def near(k,z,tol):
    E[k]=max(E[k],abs(float(z)));ok(k,abs(z)<tol)
# Actual finite empirical spectrum = J regular points plus m points strictly concentrated elsewhere.
# Regular determinant/Herglotz evaluated without enumerating giant J or Vandermonde inversion.
for J,m,t in [(65521,200,.00041),(18001,31,.002),(8191,11,.026),(2003,7,.13),(251,1,.61),(307,1,1.)]:
  N=J+m;spot=3.1;reg=.071
  def F(z):
    u=np.exp(1j*J*(z-reg)); v=np.exp(1j*(z-spot))
    return (J*(1+u)/(1-u)+m*(1+v)/(1-v))/N
  def pot(x,b):
    return b/2+(np.log(abs(1-np.exp(1j*J*(x-reg+1j*b))))+m*np.log(abs(1-np.exp(1j*(x-spot+1j*b)))))/N
  if t<.01:ok('remote_global_strip_really_fails',abs(F(spot+.25j*t)-1)>.25)
  for alpha in [0,.45,.72,5.8]:
    Z=alpha+.5j*t
    for _ in range(50):Z=alpha+.5j*t*F(Z)
    c=Z.real;b=Z.imag; qx=F(Z).imag/2
    near('actual_complex_stationary',abs(Z-alpha-.5j*t*F(Z)),1e-12)
    near('real_saddle_derivative',(c-alpha)/t+qx,5e-12)
    xvals=list(np.linspace(-4*math.pi,4*math.pi,601))+[0.,spot-c,2*math.pi+spot-c,-2*math.pi+spot-c]
    xvals += [t*z for z in np.linspace(-5,5,81)]
    for s in xvals:
      gauss=s*s/(2*t)+pot(c+s,b)-pot(c,b)-s*qx
      ok('global_all_windings_horizontal_gaussian',gauss+1e-12>=s*s/(4*t))
      if abs(s)<=math.pi:
        bound=abs(s)*(1+math.log1p(abs(s)/t))
        ok('near_far_periodic_log_actual',abs(pot(c+s,b)-pot(c,b)-s*qx)<=2*bound+1e-12)
    for y in [t*.001,t*.061,t*.125,t*.19,t*.25]:
      ok('true_central_reference',-y*y/(2*t)+pot(c,y)<=-b*b/(2*t)+pot(c,b)-t/64)
# Complex half-power positivity and positive harmonic mass normalization.
for mass,loc in [(.001,.0),(.023,1.3),(.11,4.2),(.63,.91)]:
 for y in [.005,.02,.1,.4,.7]:
    x=2*np.pi*np.arange(32768)/32768
    u=np.exp(-y+1j*(x-loc));H=mass*(1+u)/(1-u);h=np.sqrt(H)
    ok('half_power_controls_complex_not_real',np.all(h.real+1e-14>=np.sqrt(abs(H))/math.sqrt(2)))
    near('half_power_positive_mass',h.real.mean()-math.sqrt(mass),1e-12)
# Enumerate all positive Fourier terms in an independently assembled unfolded random-origin statistic.
for N in [5,7,11,15,23]:
 for phase in [np.arange(N)/N,(np.arange(N)%3)/4,(np.arange(N)**2%29)/29]:
    ps=np.arange(max(1,N-3),N+4);M=97;X=np.arange(M)/M
    g=np.array([.22+.04j+math.sin(jj*1.13) for jj in ps])
    p=np.exp(2j*np.pi*ps[:,None]*phase[None,:]).sum(1)
    Z=sum(g[j]*np.exp(2j*np.pi*k*(phase[:,None]-X[None,:])).sum(0)/N for j,k in enumerate(ps))
    near('positive_band_root_Parseval',np.mean(abs(Z)**2)-np.sum(abs(g*p)**2)/N**2,1e-10)
    near('centering_no_zero_frequency',abs(Z.mean()),1e-12)
# Direct differentiation of actual rooted finite Laplace integrals, compare smooth trace gradient.
for N in [5,9,13,21]:
 for phase in [np.arange(N)/N,(np.arange(N)%3)/4,(np.arange(N)**2%29)/29]:
    X=np.arange(4096)/4096;R=1.27
    d=(np.remainder(phase[:,None]-X[None,:]+.5,1)-.5)*N
    f=np.maximum(1-(d/R)**2,0.)**3
    df=np.where(abs(d)<R,-6*d/R**2*(1-(d/R)**2)**2,0)
    gradient=(N/(2*math.pi))*np.mean(-np.exp(-f.sum(0))[None,:]*df,axis=1)
    for v in gradient:ok('uniform_per_eigenangle_gradient',abs(v)<=1/math.pi+1e-6)
    ok('normalized_group_carre_bound',np.dot(gradient,gradient)/N<=1/math.pi**2+1e-6)
print(json.dumps({'counts':dict(sorted(C.items())),'total':sum(C.values()),'numerical_max_errors':dict(sorted(E.items())),'scope':'finite quantitative contour, Fourier, positive-harmonic and normalized gradient diagnostics; not a proof of the weak point-process equivalence'},sort_keys=True,indent=2))
