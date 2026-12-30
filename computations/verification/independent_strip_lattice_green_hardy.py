"""Finite controls: independent nearest-neighbor strip boundary solve, two-stage angle-dependent loss and Hardy checks."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,cmath,json
from collections import Counter
import numpy as np
from scipy.integrate import quad
C=Counter();M={}
def ck(key,ok):
    if not ok: raise ArithmeticError(key)
    C[key]+=1
def err(key,x):M[key]=max(abs(float(x)),M.get(key,0.))
# Killed simple random walk in the lattice strip 0<j<m, n>0. Dirichlet at
# 0 or m in height, value one on vertical wall n=0. Odd DST modes solve
# all boundary and harmonic recurrence tests independent of the conformal map.
for m in (24,48,96,192):
    t=np.pi*np.arange(1,m,2)/m
    mode=2/np.tan(t/2)/m
    rho=np.exp(-np.arccosh(2-np.cos(t)))
    def prob(n,j):return float((mode*np.sin(t*j)*rho**n).sum())
    for j in range(1,m):
        ck('lattice_wall_boundary',abs(prob(0,j)-1)<1.9e-14)
    for jf in (2,4,7,9,13,16,19,21):
        j=round(m*jf/24)
        for df in (3,6,9,14,24,36):
            n=round(m*df/24);P=prob(n,j);rhs=(prob(n+1,j)+prob(n-1,j)+prob(n,j+1)+prob(n,j-1))/4
            ck('killed_lattice_mean_value',abs(P-rhs)<3e-15)
            continuum=2/math.pi*math.atan(math.sin(math.pi*j/m)/math.sinh(math.pi*n/m))
            err('grid_scaled_halfstrip_error',m*m*(P-continuum))
            ck('sharp_one_sided_by_finite_difference',abs(P-continuum)<7/m**2)
# Stopping in a bounded analytic disk first, then on a random interior
# horizontal line: the Cauchy loss depends on the very same disk angle.
# The Herglotz Green defect conditionally is an explicit integral of the
# Cauchy kernel over the scale interval [L-w,L-w+2 delta] divided by 2.
t=2*np.pi*(np.arange(512)+.29)/512
for L in (.9,1.8,3.2):
    for y0 in (.36*L,.58*L,.71*L):
        eta=.10*L*np.exp(1j*t)+.024j*L*np.exp(3j*t)
        x=eta.real;w=y0+eta.imag
        delta=L*(.055+.019*np.cos(t+.82)+.011*np.sin(2*t))
        v=w-delta
        ck('variable_dependent_loss',v.min()>0 and w.max()<L and np.abs(np.corrcoef(x,delta)[0,1])>.2)
        def green(v,s):return np.log1p(4*L*v/(s*s+(L-v)**2))/(4*np.pi)
        def lam(s):return np.mean(np.log1p(4*delta*(L-w+delta)/((s-x)**2+(L-w)**2)))/(4*np.pi)
        for sx in (-11.,-2.7,-.32,0,.24,.89,2.1,10.):
            s=L*sx
            emp=green(y0,s)-np.mean(np.log1p(4*v*(L+delta)/((s-x)**2+(L-v+delta)**2)))/(4*np.pi)
            ck('correlated_green_positive_density',lam(s)>0 and abs(emp-lam(s))<2.8e-15)
        sm=quad(lam,-np.inf,np.inf,epsrel=5e-14,epsabs=5e-14)[0]
        ck('green_positive_loss_mass',abs(sm-delta.mean())<7e-12)
        for kn in (.08,.25,.7,1.35,2.4,4.7):
            k=kn/L;phase=np.exp(1j*k*x);omega=np.sinh(k*L);lo=np.mean(phase*np.exp(-k*delta)*np.sinh(k*(L-v)))/omega;up=np.mean(phase*np.exp(-k*delta)*np.sinh(k*v))/omega
            # This transform is derived from the positive mixture of Cauchy
            # kernels, independently of the upper-edge discrepancy.
            Lh=np.mean(phase*(np.exp(-k*(L-w))-np.exp(-k*(L-w+2*delta))))/(2*k)
            ck('two_complex_edge_symbols',abs(lo-np.sinh(k*(L-y0))/omega-k*Lh/omega)<3e-14 and abs(up-np.sinh(k*y0)/omega+k*(1+1/np.tanh(k*L))*Lh)<3e-14)
            # Fourier transform the positive expression directly. QUADPACK's
            # oscillatory weights avoid an artificial finite spatial window.
            def ll(z):return lam(z)+lam(-z)
            def ls(z):return lam(z)-lam(-z)
            q=quad(ll,0,np.inf,weight='cos',wvar=k,epsabs=3e-11,limit=140)[0]+1j*quad(ls,0,np.inf,weight='sin',wvar=k,epsabs=3e-11,limit=140)[0]
            ck('direct_complex_green_transform',abs(q-Lh)<2e-10)
            def K(z):
                e=np.exp(-np.pi*abs(z)/L)
                return (np.pi/L**2)*e/(1+e)**2
            qk=2*quad(K,0,np.inf,weight='cos',wvar=k,epsabs=3e-12,limit=140)[0]
            ck('real_space_logistic_transform',abs(qk-k/omega)<3e-11)
# Discrete Hilbert transform on band-limited real tests (FFT multiplier sign),
# including non-integer p both sides of 2. Compare recovered analytic
# moments, reverse transform, and the sharp upper/reverse constants.
n=1024;th=2*np.pi*np.arange(n)/n;sgn=np.sign(np.fft.fftfreq(n));sgn[n//2]=0
for j in range(1,32):
    v=sum(((j*k+2)%11-5)*np.cos(k*th)+((4*j+k)%7-3)*np.sin(k*th) for k in range(1,10))
    v-=np.mean(v);w=np.fft.ifft(-1j*sgn*np.fft.fft(v)).real;r=np.fft.ifft(-1j*sgn*np.fft.fft(w)).real
    ck('double_hilbert_mean_zero',max(abs(r+v))<3e-13)
    for p in (1.2,1.5,1.9,2,2.2,3.3,4.,5.):
        cp=1/math.tan(np.pi/(2*max(p,p/(p-1))));vp=np.mean(abs(v)**p)**(1/p);wp=np.mean(abs(w)**p)**(1/p)
        ck('double_sided_pichorides_controls',wp<=cp*vp+2e-13 and vp<=cp*wp+2e-13)
    for k in range(1,8):
        z=(-w+1j*v)/max(1,max(abs(w)+abs(v)))
        ck('joint_centered_complex_moment',abs(np.mean(z**k))<1e-14)
print(json.dumps({'scope':'finite independent checks, not a fully formalized limiting theorem','counts':dict(sorted(C.items())),'maxima':{k:float('%.12g'%v) for k,v in sorted(M.items())}},indent=2))
