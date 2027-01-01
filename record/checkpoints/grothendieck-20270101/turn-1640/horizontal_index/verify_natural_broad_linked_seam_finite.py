import json, math, random
from fractions import Fraction as F
import numpy as np
from numpy.polynomial.legendre import leggauss

def require(c, label):
    if not c:
        raise RuntimeError(label)

rng = random.Random(152654)
# Gauge algebra: symbolic independent positive q and endpoint factors.
for _ in range(600):
    Q = [F(rng.randint(1,99),rng.randint(1,99)) for _ in range(4)]
    A0,A,B0,B = [F(rng.randint(1,99),rng.randint(1,99)) for _ in range(4)]
    prod = (Q[0]/(A0*B))*(Q[1]/(A*B0))*(Q[2]/(A*B))/(Q[3]/(A0*B0))*(A*B)**2
    require(prod == Q[0]*Q[1]*Q[2]/Q[3], 'gauge square')
# Direct numerical quadrature for actual compact smooth-flat cutoff.
# On inner half =1; smooth transition logistic with all derivatives flat.
x, w = leggauss(420)
y = (np.abs(x)-0.25)/0.75
psi = np.ones_like(y)
mask=(y>0)&(y<1)
a=y[mask]
psi[mask]=1/(1+np.exp(np.clip(-1/a+1/(1-a),-700,700)))
psi[y>=1]=0
v=w*psi
errs=[]
for t in (2.,4.,8.,12.,16.,24.,32.,48.,64.):
    real=float(t*(v@np.cos(2*np.pi*t*x[:,None]*x[None,:])@v))
    imag=float(t*(v@np.sin(2*np.pi*t*x[:,None]*x[None,:])@v))
    require(abs(imag)<1e-12,'odd phase')
    errs.append(abs(real-1))
require(max(errs[-3:])<5e-4,'large t Fourier')
# Alternative exact Gaussian model: q prefactor is essential, not sqrt q.
gauss=0
for q in (0.25,0.5,1.0,2.0,4.0):
    for R in (2,4,8,16,32,64):
        t=q*R**2
        right=t/math.sqrt(1+t*t)
        wrong=right/math.sqrt(q)
        require(0<right<=1,'Gaussian limit')
        if R==64 and q!=1:
            require(abs(wrong-1)>0.25,'adverse sqrt-q')
        gauss += 1
# Exact real 2x2 cone corrections; base margin more than all changes.
for _ in range(1200):
    a,b,c,d=[F(rng.randint(10,100),10) for _ in range(4)]
    err_re=F(rng.randint(-10,10),10**5)
    err_im=F(rng.randint(-10,10),10**5)
    eps=F(1,50)
    u=-(1-eps)*err_re; z=-(1-eps)*err_im
    den=a*d+b*c
    h=(d*u+c*z)/den; k=(b*u-a*z)/den
    require(a*h+c*k ==u and b*h-d*k==z,'Cramer exact')
    require(abs(h)<eps and abs(k)<eps,'positive mask')
    require(0<=1-eps+h<=1 and 0<=1-eps+k<=1, 'positive mask margin')
# Proper-strip inclusion-exclusion: exact Gaussian model and compact quadrature.
def gaussian(t):
    return t/math.sqrt(1+t*t)
def compact(t):
    return float(t*(v@np.cos(2*np.pi*t*x[:,None]*x[None,:])@v))
proper=[]
for R in (2.,4.,8.):
    proper.append(compact(R**2)-2*compact(math.sqrt(R))+compact(1/R))
require(proper[-1] < -.75,'compact proper strip negative')
prop_gauss=[]
for R in (4.,16.,64.,256.,1024.,4096.):
    g=gaussian(R**2)-2*gaussian(math.sqrt(R))+gaussian(1/R)
    prop_gauss.append(g)
require(abs(prop_gauss[-1]+1)<.001,'proper Gaussian negative 1')
R=4096.
small=gaussian(R**2)-2*gaussian(R**-2)+gaussian(R**-6)
wide=gaussian(R**2)-2*gaussian(R**1.25)+gaussian(R**.5)
require(abs(small-1)<.001,'adverse overly narrow strips positive')
require(abs(wide)<.001,'adverse overly wide strips zero')
print(json.dumps({'status':'PASS','exact_gauge_cases':600,'compact_quad_cases':len(errs),'compact_large_t_max_error':max(errs[-3:]),'gaussian_cases':gauss,'exact_mask_cases':1200,'compact_proper_strip_cases':len(proper),'compact_proper_last':proper[-1],'gaussian_proper_cases':len(prop_gauss),'gaussian_proper_last':prop_gauss[-1],'adverse_thin':small,'adverse_wide':wide},sort_keys=True))
