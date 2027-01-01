#!/usr/bin/env python3
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import math,json
from fractions import Fraction as Q
import numpy as np
from pathlib import Path
from scipy.integrate import quad
from scipy.optimize import brentq

def mu(c):return 2*quad(lambda r:(1-r/c)*np.sinc(r)**2,0,c,epsabs=1e-13)[0]
c=Q(5,8)
lower=c*(1-Q(10,18)*c**2+Q(162,675)*c**4-Q(1000,8820)*c**6)
assert lower==Q(234924635,462422016)>Q(1,2)
cstar=brentq(lambda c:mu(c)-.5,.5,.625,xtol=1e-14)
# Independent quadrature of the center phase integral L: integrate sinc kernel and cos phase.
def L(c,xi):return 2*quad(lambda r:(c-r)*np.sinc(r)*math.cos(2*math.pi*xi*r),0,c,epsabs=1e-13)[0]
checks=[]
for c0 in (.4,.5,cstar,.625):
    intL=quad(lambda xi:L(c0,xi),-.5,.5,epsabs=1e-13)[0]
    err=abs(intL/c0-mu(c0));assert err<3e-13
    checks.append({'c':c0,'mu':mu(c0),'cross_L_over_c':intL/c0,'error':err})

cases=[]
for D in (8,16,32,64):
    M=math.ceil(D/cstar);cD=D/M;sub=10;n=M*sub
    x=(np.arange(n)+.5)/n-.5
    G=np.sqrt(D)/n*np.exp(2j*np.pi*D*x[:,None]*x[None,:]);C=G.conj().T@G;X=G@G.conj().T
    labels=np.arange(n)//sub;mask=labels[:,None]==labels[None,:]
    Vs=C*mask;Vu=X*mask
    s2=(np.trace(Vs@Vs)+np.trace(Vu@Vu)).real/(2*D)
    s3=(np.trace(Vs@Vs@Vs)+np.trace(Vu@Vu@Vu)).real/(2*D)
    t3=(np.trace(G@Vs@G.conj().T@Vu)).real/D
    expected=mu(cD)**2
    assert abs(t3-expected)<.004
    z3=1+4*s3+3*t3-6*s2
    assert z3<-.08
    cases.append({'D':D,'cD':cD,'s2':float(s2),'s3':float(s3),'t3':float(t3),'mu_cD_squared':expected,'cross_error':float(abs(t3-expected)),'normalized_Z3_projection_template':float(z3)})
out={'status':'PASS','rational_lower_mu_5_8':str(lower),'c_star':cstar,'mu_cstar':mu(cstar),'rigorous_cubic_upper_at_cstar':2*cstar-1.25,'phase_integral_controls':checks,'flat_critical_cross_quadrature':cases,'scope':'flat leading templates; actual micro-mask/physical trace norm errors are analytic proof, not finite-N simulation'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
