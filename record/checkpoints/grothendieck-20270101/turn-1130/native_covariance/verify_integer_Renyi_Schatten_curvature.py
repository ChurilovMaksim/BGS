"""Finite pressure-stop/gauge derivative/Schatten moment controls; no native asymptotic claim."""
if not __debug__:
    raise RuntimeError("refuse optimized mode")
import numpy as np,json
from pathlib import Path
PI2=2*np.pi; ee=lambda a:np.exp(1j*PI2*a)
rng=np.random.default_rng(16)
def norm_p(a,p,norm=False):
    v=np.linalg.svd(a,compute_uv=False)
    return float((np.sum(v**p)/(a.shape[0] if norm else 1))**(1/p))
def theta(p):
    lo,hi=0.,5*p
    for _ in range(90):
        m=(lo+hi)/2
        if 3**m+4**m>2**p:hi=m
        else:lo=m
    return (lo+hi)/2
pressure=[]
for p in (2,3,5,9):
    th=theta(p);w=np.array([3**th,4**th])/2**p
    for r in (.05,.005,.0005):
        stk=[(1.,1.,1.)];st=[]
        while stk:
            l,mu,m=stk.pop()
            if l<=r:st.append((l,mu,m))
            else:
                for c,z in zip((1/3,1/4),w):stk.append((l*c,mu/2,m*z))
        err=max(abs(mu**p-l**th*m) for l,mu,m in st)
        sum_m=sum(m for _,_,m in st);sum_mu=sum(mu**p for _,mu,_ in st)
        ratio=sum_mu/r**th
        pressure.append(dict(p=p,r=r,theta=th,stops=len(st),tiltMass=sum_m,ratio=ratio,identityError=err))
        assert err<1e-12 and abs(sum_m-1)<1e-11
        assert .25**th-1e-12<=ratio<=1+1e-12
# Actual finite gauge toy, periodic shape and mean. Fejer K_R exact for s_R.
def f(q,t):return t+.018*np.sin(PI2*q)+.033*t*np.cos(PI2*q)
def prim(q,t):return -.018/PI2*np.cos(PI2*q)+.033*t/PI2*np.sin(PI2*q)
def ss(z,R):
    d=np.arange(1,R+1,dtype=float)
    return np.sum(-np.sin(PI2*np.asarray(z)[...,None]*d)/(np.pi*d)*(1-d/(R+1)),axis=-1)
def K(z,R):
    d=np.arange(1,R+1,dtype=float)
    return 1+2*np.sum(np.cos(PI2*np.asarray(z)[...,None]*d)*(1-d/(R+1)),axis=-1)
gauges=[]
for N in (31,59,103):
    q=np.arange(N)/N;R=int(N**.6);P=ee(N*q[:,None]*q[None,:])/np.sqrt(N)
    t=.076;aq=.017;ap=.051
    def gauge(aq,ap):
        U=ee(N*prim(q+aq,t))[:,None]*P
        B=(U*ss(q-t+ap,R)[None,:])@U.conj().T
        return U,B
    U,B=gauge(aq,ap)
    normal=(U*(1-K(q-t+ap,R))[None,:])@U.conj().T
    X=np.diag(f(q+aq,t)-t)
    tangent=1j*PI2*N*(X@B-B@X)
    h=1e-7
    nerr=np.linalg.norm((gauge(aq,ap+h)[1]-gauge(aq,ap-h)[1])/(2*h)-normal,'fro')/np.sqrt(N)
    terr=np.linalg.norm((gauge(aq+h,ap)[1]-gauge(aq-h,ap)[1])/(2*h)-tangent,'fro')/np.sqrt(N)
    # exact scalar FTC for momentum Fourier shifts via quadrature
    n=3;grid,weights=np.polynomial.legendre.leggauss(64);grid=(grid+1)/2;weights=weights/2;z=q-t+ap
    ftc=-n*((1-K(z[:,None]+grid[None,:]*n/N,R))@weights)
    exact=N*(ss(z,R)-ss(z+n/N,R))
    ftcerr=float(np.max(abs(ftc-exact)))
    # spectral band projection products: cyclic adjacent-pairs identity.
    projs=[]
    for ti in np.linspace(-.08,.08,4):
        Ui=ee(N*prim(q+aq,ti))[:,None]*P
        ids=np.abs((q-ti+ap+.5)%1-.5)<.2
        projs.append(Ui[:,ids]@Ui[:,ids].conj().T)
    Q=np.array(projs);S=sum(projs)/len(projs)
    p=3;cyclic=0;paired=0
    for a in projs:
      for b in projs:
       for c in projs:
        cyclic+=np.trace(a@b@c)/len(projs)**p
        paired+=np.trace((a@b)@(b@c)@(c@a))/len(projs)**p
    projerr=max(abs(cyclic-np.trace(np.linalg.matrix_power(S,p))),abs(paired-cyclic))
    gauges.append(dict(N=N,normalError=float(nerr),tangentError=float(terr),scalarFTCError=ftcerr,projectionCyclicError=float(projerr)))
    assert max(nerr,terr)<3e-7 and ftcerr<2e-6 and projerr<2e-11
# Higher Schatten synthesis and actual unitary-difference interpolation identities.
synth=[];interp=[]
for N in (7,19,41):
  L=rng.normal(size=(N,12))+1j*rng.normal(size=(N,12));R=rng.normal(size=(N,12))+1j*rng.normal(size=(N,12))
  A=L@R.conj().T;SL=L@L.conj().T;SR=R@R.conj().T
  for p in (2,3,5,9):
    left=norm_p(A,p);right=(norm_p(SL,p)*norm_p(SR,p))**.5
    assert left<=right+1e-10
    synth.append(dict(N=N,p=p,ratio=left/right))
  Ua,_=np.linalg.qr(rng.normal(size=(N,N))+1j*rng.normal(size=(N,N)))
  delta=np.linspace(1e-3,.6,N)
  Ub=Ua@np.diag(np.exp(1j*delta));D=Ua-Ub
  for p in (2,3,5,9):
    left=norm_p(D,p,True);bound=2**(1-2/p)*norm_p(D,2,True)**(2/p)
    assert left<=bound+1e-12
    interp.append(dict(N=N,p=p,ratio=left/bound))
out=dict(scope='Finite pressure-stop identities, smooth toy gauges and algebraic Schatten transfer only',pressure=pressure,gauges=gauges,synthesis=synth,unitary_interpolation=interp,status='PASS')
Path(__file__).with_name('integer_Renyi_Schatten_curvature_finite.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',pressure=len(pressure),gauges=gauges,synthesis=len(synth),interpolation=len(interp)),indent=2))
