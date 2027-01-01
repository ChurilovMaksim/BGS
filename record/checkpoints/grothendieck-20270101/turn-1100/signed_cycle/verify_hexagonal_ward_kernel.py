#!/usr/bin/env python3
if not __debug__:
    raise SystemExit('Refuse optimized mode')
import numpy as np
from scipy.integrate import quad
from functools import lru_cache

def a(t):
    return (t-1)**2*(2-t)**2 if 1<=t<=2 else 0.
def phi(u,v):
    return a(max(abs(u),abs(v),abs(u+v)))
@lru_cache(maxsize=200000)
def b(x):
    return quad(a,1,2,weight='sin',wvar=2*np.pi*x,epsabs=1e-14)[0]
@lru_cache(maxsize=200000)
def bp(x):
    return quad(lambda t:2*np.pi*t*a(t),1,2,weight='cos',wvar=2*np.pi*x,epsabs=1e-14)[0]
def H(x,y):
    # Move to sorted nearest-gap wedge via translation/reflection symmetry.
    p,q,r=sorted((0.,x,y)); y=r-p; x=min(q-p,r-q)
    if y<1e-12: return 3*bp(0)/np.pi
    if x<1e-12: return (bp(y)+2*b(y)/y)/np.pi
    return (x*b(x)/(y*(x-y))-y*b(y)/(x*(x-y))-(x-y)*b(x-y)/(x*y))/np.pi
def direct_H(x,y):
    def f(u,v):
        return a(u+v)*np.cos(2*np.pi*(u*x+v*y))
    ans=0.
    for X,Y in ((x,y),(-x,y-x),(-y,x-y)):
        ans+=2*quad(lambda t:quad(lambda u:f(u,t-u) if (X,Y)==(x,y) else a(t)*np.cos(2*np.pi*(u*X+(t-u)*Y)),0,t,epsabs=1e-11)[0],1,2,epsabs=1e-11)[0]
    return ans
def exact_sums():
    rng=np.random.default_rng(20270101); maxerr=0.
    for N in (3,5,11,17,41):
      theta=rng.uniform(0,2*np.pi,N); M=2*N
      p={k:np.exp(1j*k*theta).sum() for k in range(-M,M+1)}
      direct=sum(phi(k/N,l/N)*p[k]*p[l]*p[-k-l] for k in p for l in p if -k-l in p)
      W=[N*abs(p[m])**2+(p[-m]*sum(p[k]*p[m-k] for k in range(1,m))).real for m in range(1,M+1)]
      sym=6*sum(a(m/N)*W[m-1] for m in range(1,M+1))
      err=abs(direct-sym)/max(1,abs(sym)); maxerr=max(maxerr,err)
      # Negative control: omitting six axes loses the quadratic exactly.
      noaxis=sum(phi(k/N,l/N)*p[k]*p[l]*p[-k-l] for k in p for l in p if -k-l in p and k*l*(-k-l)!=0)
      expected=6*N*sum(a(m/N)*abs(p[m])**2 for m in range(1,M+1))
      assert abs(direct-noaxis-expected)<1e-8*max(1,abs(expected))
    assert maxerr<1e-12
    return maxerr
def fourier():
    rng=np.random.default_rng(7); errs=[]
    pts=[(0,0),(0,1.3),(2.3,2.3),(1.2,-.4),(0.5,2.3)]
    pts.extend(map(tuple,rng.uniform(-3,3,(8,2))))
    for x,y in pts:
       d=direct_H(x,y); h=H(x,y); errs.append(abs(d-h))
    assert max(errs)<1e-10
    return len(errs),max(errs)
def periodized():
    rng=np.random.default_rng(202701); errs=[]
    for N in (3,5,11):
      M=2*N; k=np.arange(-M,M+1)
      P=np.array([[phi(i/N,j/N) for j in k] for i in k])
      for x,y in [(0,0),(.3,1.2),tuple(rng.uniform(0,N,2))]:
        direct=np.einsum('i,ij,j->',np.exp(2j*np.pi*k*x/N),P,np.exp(2j*np.pi*k*y/N))/N**2
        approx=sum(H(x+i*N,y+j*N) for i in range(-20,21) for j in range(-20,21))
        errs.append(abs(approx-direct))
    # finite square truncation retains tail; conservative tolerance.
    assert max(errs)<.002
    return len(errs),max(errs)
def tails():
    out=[]
    for y in (2,3,7,30,100,1000):
        v=max(abs(H(x,y))*(1+x)*(1+y)**2 for x in np.linspace(0,y/2,80))
        out.append((y,v))
    assert max(v for _,v in out)<10
    return out
if __name__=='__main__':
    print('finite signed hex identity max relative error',exact_sums())
    print('continuous Fourier comparisons',fourier())
    print('periodized Fourier comparisons (finite cutoff)',periodized())
    print('weighted nearest-gap envelope',tails())
    print('PASS exact finite hex identity, ridge cancellation, periodization and adverse omitted-axis control')
