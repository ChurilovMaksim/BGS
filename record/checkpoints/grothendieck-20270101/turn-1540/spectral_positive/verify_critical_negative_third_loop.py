#!/usr/bin/env python3
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import math,json
from fractions import Fraction as Q
import numpy as np
from pathlib import Path
from scipy.integrate import quad

# Exact rational lower using pi^2<10.
c=Q(2,5)
mu_lo=c*(1-Q(10)*c*c/18)
upper=1+3*c*c-(6-4*c)*mu_lo
assert upper==Q(-139,1125)
mu=2/float(c)*quad(lambda x:(float(c)-x)*np.sinc(x)**2,0,float(c),epsabs=1e-13)[0]

# Independent matrix-polynomial trace-log expansion at degree 4/6.
rng=np.random.default_rng(42);algebra=0
for n in (3,5,8):
    for _ in range(4):
        H=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));A=(H+H.conj().T)/4
        V0=A@A
        labels=np.arange(n)//2;V=V0*(labels[:,None]==labels[None,:])
        # Y=-sA+s^2 V; coefficient in -tr log(I+Y).
        polys={0:np.eye(n,dtype=complex)};co=[0j]*7
        for k in range(1,7):
            nxt={}
            for i,X in polys.items():
                for j,Y in ((1,-A),(2,V)):
                    if i+j<=6:nxt[i+j]=nxt.get(i+j,np.zeros_like(A))+X@Y
            polys=nxt
            for i,X in polys.items():co[i]+=(-1)**k*np.trace(X)/k
        z2=0.5*np.trace(np.linalg.matrix_power(A,4))-np.trace(V@V)
        z3=2*np.trace(np.linalg.matrix_power(V,3))+1.5*np.trace(A@V@A@V)-3*np.trace(np.linalg.matrix_power(A,4)@V)+.5*np.trace(np.linalg.matrix_power(A,6))
        assert abs(2*co[4]-z2)<1e-9 and abs(3*co[6]-z3)<1e-8
        algebra+=2

cases=[]
for D in (8,16,32,64):
    M=math.ceil(D/float(c));sub=6;n=M*sub
    x=(np.arange(n)+.5)/n-.5
    G=np.sqrt(D)/n*np.exp(2j*np.pi*D*x[:,None]*x[None,:])
    C=G.conj().T@G;X=G@G.conj().T
    labels=np.arange(n)//sub;mask=labels[:,None]==labels[None,:]
    Vs=C*mask;Vu=X*mask
    C2=C@C;X2=X@X
    s2=(np.trace(Vs@Vs)+np.trace(Vu@Vu)).real/(2*D)
    s3=(np.trace(Vs@Vs@Vs)+np.trace(Vu@Vu@Vu)).real/(2*D)
    t3=(np.trace(G@Vs@G.conj().T@Vu)).real/D
    z2=(np.trace(C2).real-np.trace(Vs@Vs).real-np.trace(Vu@Vu).real)/D
    z3=(2*(np.trace(Vs@Vs@Vs)+np.trace(Vu@Vu@Vu))+3*np.trace(G@Vs@G.conj().T@Vu)-3*(np.trace(C2@Vs)+np.trace(X2@Vu))+np.trace(C2@C)).real/D
    assert abs(s2-mu)<.012 and s3<=float(c)*s2+1e-8 and t3<=float(c)**2+1e-8
    cases.append({'D':D,'s2':float(s2),'s3':float(s3),'t3':float(t3),'Z2_template_per_D':float(z2),'Z3_template_per_D':float(z3)})
assert cases[-1]['Z3_template_per_D']<-0.05
out={'status':'PASS','rational_negative_upper':str(upper),'mu_c':mu,'lambda2':1-2*mu,'exact_trace_log_controls':algebra,'flat_critical_quadratures':cases,'scope':'quadrature leading Bass template; actual small-block higher terms controlled analytically, no native finite N convergence claim'}
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
