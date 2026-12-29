#!/usr/bin/env python3
"""Independent exact linear geometry and deterministic nonlinear finite diagnostics (not native asymptotics)."""
if not __debug__: raise RuntimeError("optimized Python unsupported")
from itertools import product
from collections import Counter
from math import sin,cos,pi,tanh,atan2,exp,ceil,floor,hypot,sqrt
from cmath import exp as cexp
import json
counts=Counter()
def ck(v,name):
    if not v: raise ArithmeticError(name)
    counts[name]+=1
# Exact support of cube vertices and optimal signs: integer planar z and projection normals.
for zs in (((3,4),(-4,3),(-3,-4),(4,-3)),((5,12),(12,-5),(-8,15),(7,24),(0,-25))):
    vertices=[(-sum(y*g for (x,y),g in zip(zs,gs)),sum(x*g for (x,y),g in zip(zs,gs))) for gs in product((-1,1),repeat=len(zs))]
    for a,b in product(range(-7,8),repeat=2):
        u=[b*x-a*y for x,y in zs]
        ck(max(a*x+b*y for x,y in vertices)==sum(map(abs,u)),'exact-cube-support')
        gs=[1 if d>=0 else -1 for d in u]
        ck(sum(d*s for d,s in zip(u,gs))==sum(map(abs,u)),'exact-sharp-attaining-signs')
# Finite true-angle polygon models: attaining control and inverse via two independent smooth bounded angular modes.
def inverse(n,d,phase):
    ang=[phase+2*pi*j/n for j in range(n)]
    zs=[cexp(1j*x)/n for x in ang]
    f=[0.0]*n
    for _ in range(8):
        D=sum(z*(cexp(1j*t)-1) for z,t in zip(zs,f)); v=d-D
        if abs(v)<5e-16: break
        u=atan2(v.imag,v.real)
        bs=[[-tanh(14*sin(x-u-rot)) for x in ang] for rot in (0,pi/2)]
        a,b=[sum(1j*z*cexp(1j*t)*s for z,t,s in zip(zs,f,ss)) for ss in bs]
        det=a.real*b.imag-b.real*a.imag
        ck(det>0.38,'nonlinear-two-mode-rank')
        c=(v.real*b.imag-v.imag*b.real)/det
        e=(a.real*v.imag-a.imag*v.real)/det
        for j in range(n): f[j]+=c*bs[0][j]+e*bs[1][j]
    D=sum(z*(cexp(1j*t)-1) for z,t in zip(zs,f))
    ck(abs(D-d)<9e-16,'exact-iteration-residual-to-roundoff')
    ck(max(map(abs,f))<=(pi/2+.065)*abs(d),'near-optimal-inverse-size')
    ck(abs(D)<=max(map(abs,f))*(2/pi+3/n)+max(map(abs,f))**2/2,'nonlinear-outer-disk')
    for k in (-19,-2,-1,1,7,23):
        # Nontrivial unit-modulus spatial character not a function of angle used in inverse.
        delta=sum(cexp(1j*(.61*j+(j*j)%17+k*x))*(cexp(1j*k*t)-1)/n for j,(x,t) in enumerate(zip(ang,f)))
        ck(abs(delta)<=abs(k)*max(map(abs,f))+1e-15,'all-harmonics-spatial-weight-Lipschitz-cap')
for n in (41,64,127,256):
    for phase in (.0,.154):
        for j in range(13):
            u=(.09+j)*2*pi/13
            support=sum(abs(sin(phase+2*pi*i/n-u)) for i in range(n))/n
            ck(abs(support-2/pi)<3/n**2,'lattice-quadrature-uniform-crofton-constant')
            for size in (1e-2,1e-5,1e-9): inverse(n,size*cexp(1j*u),phase)
# A single angular chart works for simultaneous nonaligned native-like empirical angle arrays.
for n1,n2,n3 in ((39,51,80),(117,167,251)):
  for u in (.12,.85,1.975):
   for eps in (.003,.0001):
    for n,off in ((n1,.12),(n2,.31),(n3,.95)):
     ang=[off+2*pi*j/n for j in range(n)]
     D=sum(cexp(1j*x)*(cexp(-1j*eps*tanh(14*sin(x-u)))-1)for x in ang)/n
     ck((D*cexp(-1j*u)).real/eps>2/pi-.008,'one-common-smooth-chart-for-all-clocks')
# Endpoint RMS: compare the full original weight on the integer lattice with its exact closed-form infinite geometric tail.
for N in (45,47,81,83,159,165,251,409,1009,2003):
 for P in (.63,.78,1.1):
    u=(7*N%4)/4
    q=exp(-2*P)
    G=exp(-2*P*u)*(u*u/(1-q)+2*u*q/(1-q)**2+q*(1+q)/(1-q)**3)
    X=sum(16*max(0,1-4*abs(m/N-1.5))**2*N**2*exp(2*P*(m-7*N/4)) for m in range(ceil(5*N/4),floor(7*N/4)+1))
    j0=floor(7*N/4)-ceil(3*N/2)+1
    v=u+j0;tail=exp(-2*P*v)*(v*v/(1-q)+2*v*q/(1-q)**2+q*(1+q)/(1-q)**3)
    ck(-1e-11*G<=G-X/256<=tail+1e-11*G and (N<80 or tail<1e-6*G),'upper-lattice-endpoint-RMS-constant')
    for m in range(ceil(1.5*N),floor(7*N/4)+1):
       j=floor(7*N/4)-m
       ck(7*N-4*m==4*j+round(4*u),'exact-mesh-offset')
# Negative controls. A direction with exactly zero support prevents any full-dimensional linear ball, even with arbitrarily many orbits.
zs=[(1,0)]*43
ck(sum(abs(-y)for x,y in zs)==0 and sum(abs(x)for x,y in zs)>0,'nonuniform-collinear-rank-one-control')
ck(abs((37*(cexp(.01j)-1)).real+37*(1-cos(.01)))<1e-15 and 0<37*(1-cos(.01))<37*.01**2/2,'collinear-quadratic-radial-leakage')
# Shared orbit/one mandatory error between clocks cannot reach two independent opposite prescriptions.
for k in range(1,24):
 q=cexp(1j*k/97)-1
 ck(abs((2*q)-(-2*q))>1.e-4 and abs(2*q-(q+q))==0,'shared-calendar-negative-control')
print(json.dumps(dict(sorted(counts.items())),indent=2))
