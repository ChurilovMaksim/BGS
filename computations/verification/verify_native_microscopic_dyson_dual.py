if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math, random, cmath
import mpmath as mp
import sympy as sp
mp.mp.dps=65
random.seed(238131)
def K(N,x): return mp.pi/N*mp.cot(mp.pi*x/N)
def KP(N,x): return -(mp.pi/N)**2-K(N,x)**2
def dual_check(N, xs, ws, sig):
    L=[sum(s*K(N,x-w) for w,s in zip(ws,sig)) for x in xs]
    H=[sum(K(N,x-w) for x in xs) for w in ws]
    gx=mp.mpf('.5')*sum(l*l+sum(s*KP(N,x-w) for w,s in zip(ws,sig)) for x,l in zip(xs,L))
    gx+=sum(K(N,xs[i]-xs[j])*(L[i]-L[j]) for i in range(len(xs)) for j in range(i+1,len(xs)))
    dw=-mp.mpf('.5')*sum(s*(h*h+s*sum(KP(N,x-w) for x in xs)) for w,s,h in zip(ws,sig,H))
    dw+=sum(K(N,ws[i]-ws[j])*sig[i]*sig[j]*(H[i]-H[j]) for i in range(len(ws)) for j in range(i+1,len(ws)))
    return abs(gx-dw)
mx=mp.mpf(0);count=0
for N in [3,5,11,21,41]:
  for p in [1,2,3]:
    for r in range(12):
      xs=sorted(mp.mpf(random.uniform(-N/2,N/2)) for _ in range(N))
      sig=[1]*(2*p)+[-1]*(2*p)
      ws=[mp.mpc(random.uniform(-.7,.7), random.choice([-1,1])*random.uniform(.2,2)) for _ in sig]
      err=dual_check(N,xs,ws,sig); mx=max(mx,err);count+=1
if not (mx<mp.mpf('1e-49')):
    raise RuntimeError(mx)
print('dual checks',count,'max discrepancy',mp.nstr(mx,9))
# Check the pointwise positivity exact all-Im b and finite periodic ratio.
for _ in range(3000):
  N=random.choice([3,5,41,101,1009]); a=random.uniform(.001,5); u=a+random.uniform(.001,10); v=random.uniform(-1e5,1e5); t=random.uniform(-math.pi,math.pi)
  lhs=abs(cmath.cosh((u+a+1j*v)/N)-math.cos(t)); rhs=abs(cmath.cosh((u-a+1j*v)/N)-math.cos(t))
  if not (lhs>=rhs-1e-12):
      raise RuntimeError('original finite predicate failed at line 30')
print('global complex-b modulus checks 3000 PASS')
# Exact symbolic time-flat comparator PDE. Shifted x,y stand for a+u,b+v.
s,S,x,y=sp.symbols('s S x y', real=True); lam=1/(sp.pi**2*(S-s)); A=S/(S-s); f=A*sp.exp(-lam*x*y)
if not (sp.simplify(sp.diff(f,s)+sp.pi**2*sp.diff(f,x,y))==0):
    raise RuntimeError('original finite predicate failed at line 34')
print('symbolic flat-at-positive-time comparator PDE PASS')
# Verify screened pair inequality for rational probe g with chosen smooth cutoff
# (numerical stress, no universal constants inferred from samples).
a=mp.mpf('.4');b=mp.mpf('1.3'); k1=b+a;k0=b-a

def gp(N,t):
    q=2*mp.pi*t/N
    # derivative of log(cosh(k1/N)-cos(q))/(cosh(k0/N)-cos(q))
    return 2*mp.pi/N*mp.sin(q)*(1/(mp.cosh(k1/N)-mp.cos(q))-1/(mp.cosh(k0/N)-mp.cos(q)))
def gp2(N,t):return mp.diff(lambda z:gp(N,z),t)
def dist(N,t):return abs(t-N*mp.nint(t/N))
def smooth_cut(d):
    if d<=mp.mpf('.25'):return mp.mpf(0)
    if d>=mp.mpf('.5'):return mp.mpf(1)
    x=4*d-1
    return x*x*(3-2*x)
def K0(N,t):
    d=dist(N,t)
    return mp.mpf(0) if d==0 else smooth_cut(d)*K(N,t)
max_ratio=mp.mpf(0); count=0
for N in [3,5,41,101,1009]:
 for mode in range(4):
  for _ in range(100):
   x=mp.mpf(random.uniform(-N/2,N/2))
   if mode==0:y=mp.mpf(random.uniform(-N/2,N/2))
   elif mode==1:y=x+mp.mpf(10)**random.randint(-30,-1)
   elif mode==2:y=x+N-mp.mpf(10)**random.randint(-30,-1)
   else:y=mp.mpf(random.uniform(-.1,.1))
   T=K(N,x-y)*(gp(N,x)-gp(N,y))-gp(N,x)*K0(N,-y)-gp(N,y)*K0(N,-x)
   ratio=abs(T)*(1+dist(N,x))**2*(1+dist(N,y))**2
   max_ratio=max(max_ratio,ratio);count+=1
print('screened pair stress checks',count,'max finite weighted ratio',mp.nstr(max_ratio,9))
