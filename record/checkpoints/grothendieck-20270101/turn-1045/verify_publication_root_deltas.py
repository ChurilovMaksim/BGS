#!/usr/bin/env python3
"""Finite tests only of complex effect bound, signed padding and weighted spectral transport."""
import sys
if sys.flags.optimize: raise RuntimeError("assertions required")
import numpy as np, itertools, math,json
from scipy.optimize import minimize_scalar, linear_sum_assignment
import sympy as sp
rng=np.random.default_rng(20270101)
def unitary(n):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));q,r=np.linalg.qr(z);return q
def opt_bound(w,eps):
    # optimize the exact 2x2 eigenvalue over 2 variables via nested bounded scalar
    def aopt(t):
        def G(a):
            diag=1-2*w.real*a+abs(w)**2*t*t
            return .5*(diag+1+math.sqrt((diag-1)**2+4*abs(w)**2*max(0.,t*t-a*a)))
        if t==0:return 1.
        res=minimize_scalar(lambda a:-G(a),bounds=(t*t,t),method='bounded',options={'xatol':1e-13})
        return max(G(t*t),G(t),-res.fun)
    if eps==0:return 1.
    res=minimize_scalar(lambda t:-aopt(t),bounds=(0,eps),method='bounded',options={'xatol':1e-12})
    return math.sqrt(max(1.,aopt(eps),-res.fun))
norm_ctl=0; max_norm_violation=0.
for n in (2,3,7):
 for _ in range(50):
    v=unitary(n);B=v@np.diag(rng.uniform(0,1,n))@v.conj().T
    P=np.diag([1]*(n//2)+[0]*(n-n//2));eps=np.linalg.norm(B@P,2)
    w=rng.normal()+1j*rng.normal()
    obs=np.linalg.norm(np.eye(n)-w*B@P,2);upper=opt_bound(w,eps)
    max_norm_violation=max(max_norm_violation,obs-upper);assert obs<=upper+1e-9
    norm_ctl+=1
# Exact constructed 2x2 extremizing value at arbitrary admissible t,a,w.
actual_ctl=0; max_attain=0.
for _ in range(100):
 t=rng.uniform(.001,.999); a=rng.uniform(t*t,t);b=math.sqrt(t*t-a*a)
 lo=b*b/a;hi=1-b*b/(1-a);c=(lo+hi)/2
 B=np.array([[a,b],[b,c]]);assert np.linalg.eigvalsh(B)[0]>=-1e-12 and np.linalg.eigvalsh(B)[-1]<=1+1e-12
 P=np.diag([1,0]);w=rng.normal()+1j*rng.normal()
 d=1-2*w.real*a+abs(w)**2*t*t
 target=.5*(d+1+math.sqrt((d-1)**2+4*abs(w)**2*b*b))
 err=abs(np.linalg.norm(np.eye(2)-w*B@P,2)**2-target)
 max_attain=max(max_attain,err);assert err<1e-10
 actual_ctl+=1
# First-order fixed-radius formula via independent grid of all t,a,z; include R=3 kink.
max_linear_error=0.;circle_ctl=0
for R,ep in itertools.product((.2,.7,1.,1.4,2.,3.,5.,12.),(1e-4,2e-5)):
    ang=np.linspace(0,2*np.pi,2049)
    z=R*np.exp(1j*ang);w=1-z
    t=ep;u=np.linspace(t,1,1001);a=t*u
    diag=1-2*w.real[:,None]*a[None,:]+np.abs(w[:,None])**2*t*t
    val=.5*(diag+1+np.sqrt((diag-1)**2+4*np.abs(w[:,None])**2*(t*t-a[None,:]**2)))
    best=math.sqrt(val.max())
    slope=(best-1)/ep;target=.5*max(R+1,2*R-2)
    max_linear_error=max(max_linear_error,abs(slope-target));assert abs(slope-target)<3e-3*max(1,R)
    circle_ctl+=1

# Exact signed time-dependent padding. Independent brute-force history update, suffix maps.
pad_ctl=0; bad_pad=0
K=2;d=2;g=1
def histories(l):return list(itertools.product(range(K),repeat=l))
def states(l):return [(h,a) for h in histories(l) for a in range(d)]
def U(l,k,weights):
    st=states(l);ix={x:i for i,x in enumerate(st)};A=sp.zeros(len(st))
    for j,(h,a) in enumerate(st):
      suffix=h[-k:] if k else ()
      h2=(h[1:]+(a,)) if l else ()
      for b in range(d):A[ix[(h2,b)],j]=weights[(suffix,a,b)]
    return A
def C(l,j):
    st=states(l);ia={x:i for i,x in enumerate(states(l-j))};out=sp.zeros(len(ia),len(st))
    for a,(h,x) in enumerate(st):out[ia[(h[j:],x)],a]=1
    return out
def S(l,kind):
    st=states(l);ix={x:i for i,x in enumerate(st)};out=sp.zeros(len(st))
    for a,(h,x) in enumerate(st):
      new=(tuple((v+1)%K for v in h), (x+kind)%d)
      out[ix[new],a]=(-1)**x
    return out
for k,l in ((0,1),(0,3),(1,3),(2,3)):
 for _ in range(3):
    ws=[{(h,a,b):int(rng.integers(-2,3))+sp.I*int(rng.integers(-1,2)) for h in histories(k) for a in range(d) for b in range(d)} for time in range(3)]
    p=sp.eye(len(states(l)));q=sp.eye(len(states(k)))
    for t,wg in enumerate(ws):
      a,b=U(l,k,wg),U(k,k,wg); sl,sk=S(l,t%2),S(k,t%2)
      assert C(l,l-k)*a==b*C(l,l-k)
      assert C(l,l-k)*sl==sk*C(l,l-k)
      for j in range(1,l-k+1):
        for v in C(l,j).nullspace():assert C(l,j-1)*a*v==sp.zeros(len(states(l-j+1)),1)
      p=sl*a*p;q=sk*b*q
      assert sp.expand(sp.trace(p)-sp.trace(q))==0,(k,l,t,sp.expand(sp.trace(p)-sp.trace(q)))
      for j in range(1,3):assert sp.expand(sp.trace(p**j)-sp.trace(q**j))==0,(k,l,t,j)
      pad_ctl+=1
assert sp.trace(sp.Matrix([[0,1],[1,0]])*sp.Matrix([[0,1],[0,0]]))==1;bad_pad+=1

# clock spectral assignment exact identity and random basis; compare discrete costs.
clock_ctl=0; max_clock_err=0.;max_match_violation=0.
for n in (3,5,11,19):
 for M in (2,7,n,2*n):
  for _ in range(4):
   x=rng.random(n);y=rng.random(n);U,V=unitary(n),unitary(n)
   P=np.abs(U.conj().T@V)**2
   dd=np.abs((x[:,None]-y[None,:]+.5)%1-.5)
   C=sum(np.abs(np.exp(2j*np.pi*m*dd)-1)**2 for m in range(1,M+1))/M
   exact=(P*C).sum()/n
   direct=sum(np.linalg.norm(U@np.diag(np.exp(2j*np.pi*m*x))@U.conj().T-V@np.diag(np.exp(2j*np.pi*m*y))@V.conj().T,'fro')**2/n for m in range(1,M+1))/M
   max_clock_err=max(max_clock_err,abs(exact-direct));assert abs(exact-direct)<1e-10
   i,j=linear_sum_assignment(C);opt=C[i,j].mean()
   max_match_violation=max(max_match_violation,opt-exact);assert opt<=exact+1e-10
   assert np.all(C>=.125*np.minimum(1,M*M*dd*dd)-1e-13)
   assert np.all(C<=4*np.pi*np.pi*np.minimum(1,M*M*dd*dd)+1e-13)
   clock_ctl+=1
# Aliased clock calendar adverse.
assert max(abs(cmath) for cmath in (np.exp(2j*np.pi*m/3)-1 for m in (3,6,9)))<1e-12
print(json.dumps(dict(status='PASS',scope='finite tests only; no native asymptotic or analytical theorem formalization',
    complex_norm_controls=norm_ctl,max_norm_violation=max_norm_violation,exact_2x2_attainments=actual_ctl,max_attainment_error=max_attain,
    fixed_radius_slope_cases=circle_ctl,max_linear_slope_error=max_linear_error,signed_padding_chronological_checks=pad_ctl,
    incompatible_boundary_countercontrol=bad_pad,clock_matrix_checks=clock_ctl,max_clock_identity_error=max_clock_err,
    max_assignment_violation=max_match_violation,alias_countercontrol=True),indent=2,sort_keys=True))
