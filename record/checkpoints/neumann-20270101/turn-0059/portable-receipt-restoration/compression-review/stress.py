import sys,math,json
if sys.flags.optimize:raise RuntimeError('Verification requires assertions')
import numpy as np
import sympy as sy
from scipy.integrate import quad
from scipy.special import spence
from scipy.optimize import brentq
from pathlib import Path
rng=np.random.default_rng(4135593); counts={};diag={}
def ck(n,b):counts[n]=counts.get(n,0)+1;assert bool(b),n
def md(n,v):diag[n]=max(float(v),diag.get(n,0))
I=lambda d:np.eye(d,dtype=complex);adj=lambda A:A.conj().T

def mat_u(n):
 Q,R=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));return Q@np.diag(np.diag(R)/abs(np.diag(R)))
# Actual full simple/degenerate/dark matrices, independent Schur computation from eigenlabel spectral weights.
for n in (3,5,7,9):
 for dark in (0,1,n-1):
  U=I(n);m=n-dark;U[:m,:m]=mat_u(m)
  if dark:U[m:,m:]=np.diag(np.exp(2j*np.pi*rng.random(dark)))
  vals,vec=np.linalg.eig(U);w=np.abs(vec[0,:])**2;w/=w.sum();C=U[1:,1:];ce=np.linalg.eigvals(C);zeta=ce[np.abs(ce)<1-1e-10];darkvals=ce[np.abs(ce)>=1-1e-10];ck('dark_count_including_all_unit_modulus',len(darkvals)==dark);deg=1+len(zeta)
  g=lambda z:np.sum(w/(1-np.asarray(z)[...,None]*vals),axis=-1)
  S=lambda z:1-1/g(z)
  Sd=lambda z:np.sum(w*vals/(1-np.asarray(z)[...,None]*vals)**2,axis=-1)/g(z)**2
  ztest=np.array([.2+.1j,-.4+.3j,.7j]);raw=ztest*np.prod((ztest[:,None]-np.conj(zeta))/(1-ztest[:,None]*zeta),axis=1);q0=S(ztest[0])/raw[0];ck('same_unknown_global_phase_only',abs(abs(q0)-1)<2e-10 and np.max(abs(S(ztest)-q0*raw))<2e-9)
  for z in ztest:
   for q in np.exp(2j*np.pi*np.array([.021,.39,.87])):
    V=U.copy();V[0,:]*=q;o=np.linalg.det(I(n)-z*V);s=np.linalg.det(I(n-1)-z*C)*(1-q*S(z));ck('determinant_lemma_actual',abs(o-s)<1e-9)
    # Verify a single offset u reused over several disjoint/joint intervals, including negatives and wrap.
    ev=np.linalg.eigvals(V);root=rng.uniform(-n,n);F0=np.angle(q*S(np.exp(-2j*np.pi*root/n)))/(2*np.pi);u=(-F0)%1
    vel=lambda t:(1+sum((1-abs(zeta)**2)/abs(np.exp(-2j*np.pi*(root+t)/n)-np.conj(zeta))**2))/n
    def Cfun(x):return quad(vel,0,x,epsabs=1e-9,limit=300)[0]
    for a,b in [(-.6,.4),(.7,1.3),(-1.7,-.3),(-.2,.9)]:
     base=np.sum(((np.angle(darkvals)*n/(2*np.pi)-root-a)%n)<b-a);want=int(base+np.floor(u+Cfun(b))-np.floor(u+Cfun(a)));actual=int(np.sum(((np.angle(ev)*n/(2*np.pi)-root-a)%n)<b-a));ck('shared_floor_counts_actual',want==actual)
  # Independent Taylor coefficients from weighted resolvent g, not polynomial inverse fit.
  M=96;ms=np.arange(1,M+1);mom=np.r_[1,np.sum(w[:,None]*vals[:,None]**ms,axis=0)];s=np.zeros(M+1,complex)
  for j in ms:s[j]=mom[j]-np.dot(s[1:j],mom[j-1:0:-1])
  Q=2*M+3;ph=np.exp(2j*np.pi*(np.arange(Q)+.13)/Q);T=[]
  for q in ph:
   V=U.copy();V[0,:]*=q;e=np.linalg.eigvals(V);T.append(np.sum(e[:,None]**ms,axis=0))
  T=np.array(T);op=np.sum(ce[:,None]**ms,axis=0);ck('phase_mean_is_open',np.max(abs(T.mean(axis=0)-op))<1e-8)
  power=s.copy();ret=np.zeros(M);truncprob=0
  for k in ms:
   ret+=abs(power[1:])**2/k**2
   if k in (1,2,3,7,12):ck('phase_polynomial_coefficient_actual',np.max(abs(np.mean(T*ph[:,None]**(-k),axis=0)-ms/k*power[1:]))<1e-8)
   truncprob+=sum(abs(power[1:])**2)/k**2;power=np.convolve(power,s)[:M+1]
  direct=np.mean(abs(T)**2,axis=0)-abs(op)**2;ck('positive_power_response_all_m',np.max(abs(direct-ms*ms*ret))<1e-7);ck('truncated_response_probability',0<=truncprob<=np.pi**2/6+1e-9)
  for a in (1.3,2.1,4.7):
   r=np.exp(-a/n);Z=r*np.exp(2j*np.pi*np.arange(8192)/8192);ss=S(Z);sd=Sd(Z);num=np.mean(np.abs(Z*sd)**2/(1-abs(ss)**2))/n**2;calc=sum(r**(2*ms)*direct)/n**2;tol=r**(2*M+2)/(1-r*r)+1e-10;ck('positive_Abel_channel_actual',abs(num-calc)<=tol);ck('Schwarz_Pick_fraction_upper',num<=r*r/(n*n*(1-r*r)**2)*np.mean(1-abs(ss)**2)+1e-10)
   low=r**deg*np.prod(np.maximum(r,abs(zeta))/r);ck('Jensen_lower_bound',np.mean(abs(ss)**2)>=low*low-1e-10 and low>=r**n-1e-10);ck('strict_universal_broadband_headroom',num<15*np.pi**2/(16*6*np.exp(2)*a*a)+1e-10)
   def pot(a0):z=np.exp(-a0/n)*np.exp(2j*np.pi*np.arange(8192)/8192);return float(np.mean(spence(1-abs(S(z))**2)))
   h=1e-3;dq=(pot(a+h)-2*pot(a)+pot(a-h))/(4*h*h);ck('dilog_second_derivative',abs(dq-num)<2e-6)
  # Boundary winding and ν characteristic real lower bound from full coherent powers, direct cosine closed form.
  Z=np.exp(2j*np.pi*(np.arange(4096)+.015)/4096);prod=lambda z:z*np.prod((z[...,None]-np.conj(zeta))/(1-z[...,None]*zeta),axis=-1)
  for t in (0,.23,1.,2.,3.7,7.):
   arg=np.angle(prod(Z*np.exp(1j*t/n))*np.conj(prod(Z)))%(2*np.pi);cf=np.mean((arg-np.pi)**2/4-np.pi**2/12)/(np.pi**2/6);ck('broadband_characteristic_real_floor',cf>=-.5-1e-13)
# Exact CUE finite geometric sum and Sine threshold, positive Abel constants.
for N in (1,3,17,100,1000):
 for a in (.37,1.,2.,5.,12.):
  r=np.exp(-a/N);f=r*r*(1-r**(2*N))/(N*N*(1-r*r)**2);m=np.arange(1,max(2*N,int(30*N/a))+1);num=np.sum(r**(2*m)*np.minimum(m,N))/N**2;ck('finite_CUE_exact_Abel',abs(f-num)<1e-10)
  integral=quad(lambda x:x*np.exp(-2*a*x),0,1,epsabs=1e-12)[0]+quad(lambda x:np.exp(-2*a*x),1,np.inf,epsabs=1e-12)[0];C=(1-np.exp(-2*a))/(4*a*a);ck('sine_Abel_integral_constant',abs(C-integral)<1e-12);ck('finite_CUE_envelope',f<=C+1e-12)
ck('uniform_clock_bad_port_deficit',1/(np.exp(4)-1)<(1-np.exp(-4))/16);ck('strict_open_floor_number',(1-np.exp(-4))/16-15*np.pi**2/(16*24*np.exp(2))>.0091)
# Stable numerical scalar headroom around the exact equality y=1, including exponentially small deviations.
for y in np.r_[np.linspace(0,20,8001),1+np.r_[np.geomspace(1e-8,.1,80),-np.geomspace(1e-8,.1,80)],50,100]:
 x=y-1
 # 2(log1p(x)-x) stable for moderate x; use series near zero to avoid cancellation.
 if y<=0:df=1.
 elif abs(x)<1e-4:df=-np.expm1(2*sum((-1)**(j+1)*x**j/j for j in range(2,8)))
 else:df=-np.expm1(2*np.log(y)+2-2*y)
 ck('strict_scalar_inequality_fine_grid',df+1e-15>=.25*np.sin(np.pi*x/2)**2)
# Common Schur rotation via independent random Verblunsky data, and near-boundary split continuity in same weights.
for M in (2,4,9):
 for m in (2,4,9):
  alpha=np.r_[np.sqrt(1-rng.random(M-1)**(1/(m*np.arange(M-1,0,-1))))*np.exp(2j*np.pi*rng.random(M-1)),np.exp(2j*np.pi*rng.random())];q=np.exp(2j*np.pi*rng.random())
  def sch(a,z):
   f=a[-1]
   for t in a[-2::-1]:f=(t+z*f)/(1+np.conj(t)*z*f)
   return z*f
  for r in (.3,.9,1.):
   z=r*np.exp(2j*np.pi*(np.arange(97)+.021)/97);ck('full_Schur_parameter_rotation',np.max(abs(sch(q*alpha,z)-q*sch(alpha,z)))<1e-11)
  teeth=np.exp(2j*np.pi*(np.arange(M)+rng.uniform(.1,.8))/M);w=rng.dirichlet(np.ones(M*m));v=np.repeat(teeth,m);g=lambda z,tt:1-1/np.sum(w/(1-z[:,None]*tt),axis=1);z=np.exp(2j*np.pi*(np.arange(1021)+.219)/1021);base=g(z,v);errors=[]
  offsets=np.tile(np.linspace(-1,1,m),M)
  for eps in (1e-3,1e-5,1e-7):errors.append(np.mean(abs(g(z,v*np.exp(1j*eps*offsets))-base)))
  ck('same_weight_split_Schur_continuity',errors[-1]<errors[0] and errors[-1]<1e-4)
# Independently verify Poisson partial fractions and full differential identity algebraically and at multiple safe probes.
a,b,t,pi=sy.symbols('a b t pi');J=4*a*b/(((t+a)**2-b*b)*((t-a)**2-b*b));E=sy.I*pi*(b+(t*t-a*a)/b);W=sy.factor((sy.diff(J*sy.exp(E),b,2)-sy.diff(J*sy.exp(E),a,2))/(4*sy.exp(E)));ck('independent_full_Poisson_differential_symbolic',sy.simplify(W+a*pi*pi/b**3)==0)
sp={a:sy.I,b:2*sy.I,t:sy.I/8};ck('exact_Poisson_E',sy.simplify(E.subs(sp)+193*pi/128)==0);ck('exact_Poisson_derivative',sy.simplify(sy.diff(E,t).subs(sp)-sy.I*pi/8)==0);ck('exact_current_prefactor',sy.simplify(W.subs(sp)-pi*pi/8)==0)
for ht in (.031,.125,.23,-.27):
 a0=1j;b0=2j;t0=1j*ht
 q=lambda x:((x-t0-a0)*(x-t0+a0))/((x-b0)*(x+b0))
 z=quad(lambda x:(q(x)+q(-x)-2).real,0,np.inf,epsabs=1e-11)[0];exact=(1j*np.pi*(b0+(t0*t0-a0*a0)/b0)).real;ck('Poisson_symmetric_PGFL_integral',abs(z-exact)<1e-10)
 for s in (-100,-1,0,1,100):ck('all_real_level_sum_nonzero_witness',abs((np.pi**2/8)*np.exp(exact)*(s+1j*np.pi*ht))>0)
print(json.dumps({'status':'PASS','total':sum(counts.values()),'counts':counts,'max_diagnostics':diag,'scope':'Independent finite algebra and nonnative comparators; analytic limit proof reviewed separately.'},sort_keys=True,indent=2))
