import numpy as np
from scipy.optimize import brentq
from math import pi
rng=np.random.default_rng(20261231)
def req(v,msg):
    if not v: raise RuntimeError(msg)
def Q(x,r):
    return 2*r*np.sin(2*pi*x)/(1-2*r*np.cos(2*pi*x)+r*r)
def reflect(th,w,z):
    out=[]
    for j in range(len(th)):
        a=th[j];b=th[j+1] if j+1<len(th) else th[0]+1
        fun=lambda y: np.sum(w/np.tan(pi*(y-th)))-z
        out.append(brentq(fun,a+1e-12,b-1e-12,xtol=2e-14))
    return np.array(out)%1
count=0;max_tag=0.;max_eq=0.;max_comp=0.
for n in (41,101,201):
    for mode in (0,1):
        # two nonuniform profiles, with one very small-gap cluster
        th=np.arange(n)/n if mode==0 else np.r_[np.linspace(0,.15,n//2,endpoint=False),np.linspace(.15,1,n-n//2,endpoint=False)]
        for z in (-8.,-.3,0.,1.7,12.):
            w=rng.exponential(size=n);w/=sum(w);out=reflect(th,w,z)
            max_eq=max(max_eq,np.max(abs(np.array([np.sum(w/np.tan(pi*(y-th))) for y in out])-z)))
            for R in (2.,8.,25.):
                r=np.exp(-2*pi*R/n)
                x=rng.random(200)
                G=np.mean(Q(x[:,None]-th,r),axis=1);Gp=np.mean(Q(x[:,None]-out,r),axis=1)
                max_tag=max(max_tag,R*np.max(abs(Gp-G)))
                # exact compensated cot formula plus centered-mark broad tag
                y=x[0]+.13/n
                cot=np.sum(w/np.tan(pi*(y-th)))
                centered=np.sum(w*(1/np.tan(pi*(y-th))-Q(y-th,r)))
                markdiff=np.sum((w-1/n)*Q(y-th,r))
                tag0=np.mean(Q(y-th,r))
                max_comp=max(max_comp,abs(cot-(centered+markdiff+tag0)))
                req(R*np.max(abs(Gp-G))<4,'tag perturbation')
                count+=1
req(max_eq<1e-5,'finite rank-one roots')
req(max_comp<1e-10,'centered gauge identity')
print('rank-one roots / tag interlacing / compensator PASS',count,'max scaled tag',max_tag,'root residual',max_eq,'identity',max_comp)
# analytic Herglotz weak tail mean checked by deterministic angular quadrature
for n in (11,21):
    th=np.linspace(0,1,n,endpoint=False)**2;w=rng.exponential(size=n);w/=sum(w)
    theta=np.arange(30000)/30000
    H=np.sum(w*(1+.87*np.exp(2j*pi*(theta[:,None]-th)))/(1-.87*np.exp(2j*pi*(theta[:,None]-th))),axis=1)
    for L in (.2,1.,4.,20.):
        T=np.real(H/(H+L));req(abs(T.mean()-1/(1+L))<1e-12,'analytic mean')
        req(np.all(T[np.abs(H)>=L]>=.5-1e-12),'weak tail event')
# exact commuting toy scalar multiplier on shifted and symmetric intervals
def prim(z): return -2*np.arctan(z)+1j*np.log1p(z*z)
shiftcount=0
for L in (5.,20.,100.,1000.):
 for g in (-4.,-.7,0.,1.8,4.):
  for lam in (.13,1.,3.2):
   for t in (.1,1.,3.):
    a,b=(-L-g)/lam,(L-g)/lam;s=L/lam
    v=lam*(prim(b)-prim(a));u=lam*(prim(s)-prim(-s))
    actual=abs(np.exp(t*v)-np.exp(t*u))
    # |e^{iφ(z)}−1|<=2sqrt(2)/(1+|z|)
    bound=4*np.sqrt(2)*t*abs(g)*lam/(L-abs(g)+lam)
    req(actual<=bound+1e-12,'shift interval comparison')
    shiftcount+=1
print('positive Herglotz mean / shifted interval semigroup PASS',shiftcount)
