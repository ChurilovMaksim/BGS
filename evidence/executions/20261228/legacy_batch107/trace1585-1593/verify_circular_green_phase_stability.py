"""Finite independent controls only; no native spectral reconstruction or statistical proof."""
if not __debug__:
    raise RuntimeError("Verification requires assertions")
import math
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigvalsh
from numpy.polynomial.legendre import leggauss

pi=math.pi
def still(x,msg):
    if not x: raise ValueError(msg)
def k0(x):
    a=abs(x)
    return math.inf if a==0 else math.log1p(math.exp(-a))-math.log(-math.expm1(-a))
def p(x): return 2*k0(x)/pi**2
def h(x):
    y=pi*np.asarray(x,dtype=float)/2
    return np.divide(np.tanh(y),y,out=np.ones_like(y),where=y!=0)
def r(x): return 1/h(x)
def qint(f,a,b): return quad(f,a,b,epsabs=4e-12,epsrel=3e-12,limit=260)[0]
pmass=2*qint(p,0,45)
pvar=2*qint(lambda s:s*s*p(s),0,49)
herr=max(abs(2*qint(lambda s:p(s)*math.cos(x*s),0,45)-h(x)) for x in [0,.03,.5,1.3,4,8])
still(abs(pmass-1)<1e-10 and abs(pvar-pi**2/6)<1e-9 and herr<2e-10,"real probability kernel")
def poison(s,y): return math.sin(2*y)/(pi*(math.cosh(2*s)-math.cos(2*y)))
def kr(s,y):
    a=math.cos(y)/math.cosh(s)
    return math.atanh(a)
serr=0.
for y in [.11,.43,1.1]:
    mass=qint(lambda s:poison(s,y),-40,0)+qint(lambda s:poison(s,y),0,40)
    serr=max(serr,abs(mass-(1-2*y/pi)))
    for s in [-3.,-.17,0,.91,4.0]:
        conv=qint(lambda x:k0(x)*poison(s-x,y),-40,0)+qint(lambda x:k0(x)*poison(s-x,y),0,40)
        serr=max(serr,abs(conv-kr(s,y)))
still(serr<1e-9,"positive strip reconstruction")
print(f"strip/real controls: mass={pmass:.12f}, variance={pvar:.12f}, Fourier max={herr:.3g}, strip max={serr:.3g}")
freq=np.array([0.,.09,.45,1.37,2.02,3.8,5.65,7.92])
D=freq[:,None]-freq[None,:]
mineigs=[]
for t in [.015,.33,1.6]:
    inter=h(D)*(1-np.exp(-t*r(D)))
    mineigs.append(eigvalsh(inter)[0])
    for q in [.3,.75,1,1.65]:
        n=np.arange(1,100001,dtype=float)
        # independent finite compound-Poisson jump product and rigorous tail bound
        val=-t+2*t*np.sum(q*q/(4*n*n-q*q))
        target=-t*(pi*q/2)/math.tan(pi*q/2)
        still(abs(val-target)<t*q*q/(1.9*len(n)), "compound mgf product")
invalid=eigvalsh(h(D)*(1-.9*np.exp(1j*D)))[0]
still(min(mineigs)>0 and invalid<-.01,"PSD and negative control")
ratios=[t/math.expm1(t)*pi*pi/6 for t in [.3,.05,.01,.001]]
still(all(a<b for a,b in zip(ratios,ratios[1:])) and ratios[-1]<pi*pi/6,"sharp ratio")
print(f"Bochner finite PSD minima={mineigs}, inadmissible-atom eigenvalue={invalid:.6g}; log-variance/vacuum {ratios}")
# Smooth transported profile D_A' computed directly; replace apparent diagonal by its actual limit.
u=lambda x:1+.32*np.cos(x)+.17*np.cos(2*x)
up=lambda x:-.32*np.sin(x)-.34*np.sin(2*x)
v=lambda x:.32*np.sin(x)+.17*np.sin(2*x)
A=lambda x:x+.32*np.sin(x)+.085*np.sin(2*x)
grid=2*pi*(np.arange(4096)+.37)/4096-pi
def dder(phi):
    d=(phi-grid+pi)%(2*pi)-pi
    b=(A(phi)-A(grid)+pi)%(2*pi)-pi
    with np.errstate(divide='ignore',invalid='ignore'):
        dd=.5*(u(phi)/np.tan(b/2)-1/np.tan(d/2))
    dd=np.where(np.abs(d)<1e-6,up(phi)/(2*u(phi)),dd)
    return np.mean(dd*u(grid))
dererr=max(abs(2*dder(x)+v(x)) for x in np.linspace(-3.1,3.1,29))
still(dererr<1e-7,"nontrivial transformed CUE force")
# Analytic disc gluing: Fejer smoothing of an arc indicator gives a bounded cutoff.
res=[]
for degree in [8,32,128]:
    n=2**16
    theta=2*pi*np.arange(n)/n
    ind=(theta<.4*2*pi).astype(float)
    modes=np.fft.fftfreq(n,1/n)
    chi=np.fft.ifft(np.fft.fft(ind)*np.maximum(1-abs(modes)/(degree+1),0)).real
    k=3*degree+7
    z=.7*chi*np.exp(1j*k*theta)+.2*(1-chi)*np.exp(2j*k*theta)
    neg=np.fft.fft(z)/n
    still(max(abs(neg[0]),np.max(abs(neg[modes<0])))<2e-12 and max(abs(z))<.701,"positive analytic modes only")
    res.append(abs(np.mean(abs(z)**2)-(.4*.7**2+.6*.2**2)))
still(res[2]<res[1]<res[0] and res[2]<.006,"gluing convex mixture")
print(f"transported true-conditional force maxerr={dererr:.3g}; analytic disk mixture errors={res}")
# Nystrom void/slope and full-mean conductor phase (edge truncation at tiny void).
X,W=leggauss(40); X=(X+1)/2; W=W/2
xij=X[:,None]-X[None,:]; sw=np.sqrt(W[:,None]*W[None,:]); eye=np.eye(len(W))
def void(L,der=False):
    if L>8: return 0.
    k=L*np.sinc(L*xij)*sw; B=eye-k
    V=np.linalg.det(B)
    if not der: return max(0.,V)
    deriv=-V*np.trace(np.linalg.solve(B,np.cos(pi*L*xij)*sw))
    return V,deriv
a=.7*pi; vac=1-a/pi
def rho(phi): return math.cos(phi/2)/math.sqrt(math.sin(a/2)**2-math.sin(phi/2)**2)
def integrate_material(fun):
    # square change at edge; Jacobian cancels rho integrable edge
    return qint(lambda s: 2*s*fun(rho(a-s*s))/pi,0,math.sqrt(a))
still(abs(integrate_material(lambda m:m)-1)<1e-8,"arc has full intensity")
for L in [.4,1,1.7]:
    vv,dd=void(L,True); c=1-vv+L*dd
    delta=vac+integrate_material(lambda m:void(m*L))-vv
    still(c>0 and delta+1e-10>=c*vac,"uniform one-void tangent lower bound")
    print(f"L={L}, conductor vacuum={vac:.3g}, void excess={delta:.8g}, guaranteed tangent floor={c*vac:.8g}")
# Guard insertion: move the labels in central guard to deterministic vacant one-sided slots.
M=8191; points=(np.arange(M)+.23)%M
gr=[]
for et in [.04,.02,.01]:
    dist=(points+M/2)%M-M/2
    sel=np.flatnonzero(abs(dist)<et*M)
    old=dist[sel]
    new=et*M+(.2+np.arange(len(sel)))/(len(sel)+.7)*et*M
    centers=np.r_[np.linspace(1.02*np.sqrt(et)*M,.47*M,70),np.linspace(-.47*M,-1.02*np.sqrt(et)*M,70)]
    def force(x,y): return (pi/M)/np.tan(pi*(x[:,None]-y[None,:])/M)
    amplitude=max(abs(np.sum(force(centers,new)-force(centers,old),axis=1)))
    gr.append(amplitude)
    still(amplitude<25*et,"guard force O(eta)")
print("guard remote force maxima at eta=.04,.02,.01:",gr)
print("PASS: fixed finite numerical checks only.")
