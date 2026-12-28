"""Finite diagnostics, not an asymptotic proof.  No network or repository I/O.
Run OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python BGS_growing_native_exterior_sine_replay.py
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import prod
import numpy as np
from scipy.special import roots_legendre

# Exact rational test of the complete Cayley density ratio, independent of (4).
def z(t,d): return ((1-d*d*t*t)/(1+d*d*t*t),2*d*t/(1+d*d*t*t))
def ext(h,d): return ((h*h-d*d)/(h*h+d*d),2*d*h/(h*h+d*d))
def dist(a,b): return (a[0]-b[0])**2+(a[1]-b[1])**2
def cweight(x,h,d):
    p=[z(t,d) for t in x]; q=[ext(k,d) for k in h]
    return prod(dist(a,b) for i,a in enumerate(p) for b in p[:i])*prod(dist(a,b) for a in p for b in q)/prod(1+d*d*t*t for t in x)
def rweight(x,h,d):
    N=len(x)+len(h)
    return prod((t-u)**2 for i,t in enumerate(x) for u in x[:i])*prod(prod((1-t*k)**2 for k in h)/(1+d*d*t*t)**N for t in x)
d=Q(3,10)
xs=[Q(-2,3),Q(-1,8),Q(7,11)]; ys=[Q(-8,9),Q(2,7),Q(3,4)]
for h in ([],[Q(0)],[Q(-1),Q(-2,5),Q(0),Q(3,5),Q(1)],[Q(2,3)]*4):
    assert cweight(xs,h,d)*rweight(ys,h,d)==cweight(ys,h,d)*rweight(xs,h,d)
print('PASS: 4 exact full-density ratio fixtures, including antipodes, endpoint exterior labels and repeats')

def bare(p,n):
    # Split dilation basis, up to a common unimportant rotation: 8 cycles of each order 5*41^(b-1), and one fixed label.
    N=p**n; keys={0:1}; T=5*p**(n-1)
    for b in range(1,n+1):
        t=5*p**(b-1)
        for k in range(t):
            v=k*(T//t); keys[v]=keys.get(v,0)+8
    xs=np.array(sorted(keys),dtype=float)*N/T
    w=np.array([keys[v] for v in sorted(keys)],dtype=int)
    assert w.sum()==N
    return xs,w

def V(t): return (1+t)*np.log1p(t)+(1-t)*np.log1p(-t)

def sample(N,nodes,mults,R,center):
    delta=np.tan(np.pi*R/N)
    u=(nodes-center+N/2)%N-N/2
    exterior=np.abs(u)>R
    h=delta*np.cos(np.pi*u[exterior]/N)/np.sin(np.pi*u[exterior]/N)
    mh=mults[exterior]; n=int(mults[~exterior].sum())
    eps=2*np.dot(h,mh)/n
    def logw(t):
        t=np.atleast_1d(np.asarray(t,dtype=float)); out=[]
        for q in np.array_split(t,max(1,(len(t)*len(h))//900000+1)):
            out.extend(-N*np.log1p((delta*q)**2)+2*(np.log1p(-q[:,None]*h[None,:])@mh))
        return np.array(out)
    a=1.5; beta=a**(-2)
    tt=np.linspace(-.9999,.9999,263)
    for sig,t in [('hi',tt),('lo',tt[np.abs(tt)<=beta])]:
        if sig=='hi': assert np.max(logw(t)+n*(V(t/a)+eps*t))<1e-10
        else: assert np.min(logw(t)+n*(V(a*t)+eps*t))>-1e-10
    t=np.array([.1,.2,.3,.4,.5,.6,-.1,-.3,-.6]); interiorerr=float(np.max(np.abs((logw(t)+n*(V(t)+eps*t))/(n*t**2))))
    # Stieltjes three-term recurrence executed on over-resolved positive Gauss-Legendre quadrature.
    x=np.array([-.65,0.,.35,.8]); y=np.tan(np.pi*x/N)/delta; yjac=(np.pi/(N*delta))/np.cos(np.pi*x/N)**2
    def ker(m):
        grid,bw=roots_legendre(m); wg=bw*np.exp(logw(grid)); f=np.ones(m)/np.sqrt(wg.sum()); fprev=np.zeros(m)
        v=np.ones(len(x))/np.sqrt(wg.sum()); vprev=np.zeros(len(x)); coef=0.; K=np.zeros((len(x),len(x)))
        for k in range(n):
            K+=np.outer(v,v)
            if k+1==n: break
            ak=np.dot(wg,grid*f*f); s=(grid-ak)*f-coef*fprev; nx=np.sqrt(np.dot(wg,s*s))
            assert np.isfinite(nx) and nx>0
            fprev,f=f,s/nx; vprev,v=v,((y-ak)*v-coef*vprev)/nx; coef=nx
        p=np.sqrt(np.exp(logw(y))*yjac); return K*p[:,None]*p[None,:]
    k1=ker(max(2*n+40,300)); k2=ker(max(3*n+60,480)); chk=float(np.max(np.abs(k1-k2)))
    assert chk<3e-7,(n,chk)
    diff=float(np.max(np.abs(k2-np.sinc(x[:,None]-x[None,:]))))
    margin=float(np.min(np.abs(np.abs(u)-R)))
    print(f'N={N}, R={R}, n={n}, s={center:g}, tilt={eps:.5g}, edge distance={margin:.5f}, interior scaled error={interiorerr:.4g}, two-quadrature kernel diff={chk:.2g}, kernel max error vs sine={diff:.5g}')
    return margin
for n,R,center in [(2,67.1,1.3),(2,67.1,5.1),(3,81.0,2.1),(3,132.0,3.8)]:
    p=41; N=p**n; nodes,mults=bare(p,n)
    assert sample(N,nodes,mults,R,center)>.05
# Nonnative bulk teeth. This reference is tested despite the simple fact that the real point process is empty at most origins on unit windows.
N=3**9; teeth=3**7; nodes=np.arange(teeth,dtype=float)*(N/teeth); mults=np.full(teeth,N//teeth)
sample(N,nodes,mults,81.5,2.0)
print('PASS: Cayley-weight sandwiches on stated finite grids and independent quadrature agreements')

