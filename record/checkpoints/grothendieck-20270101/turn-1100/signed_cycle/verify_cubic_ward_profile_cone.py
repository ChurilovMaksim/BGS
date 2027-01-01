#!/usr/bin/env python3
if not __debug__:
    raise SystemExit('Refuse optimized mode')
from fractions import Fraction as F
import math
import numpy as np
from scipy.integrate import quad

def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
      for j,y in enumerate(b): c[i+j]+=x*y
    return c
def scale(a,x): return [x*y for y in a]
def add(a,b):
    return [ (a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def integral(p,a,b):
    return sum(c*(b**(k+1)-a**(k+1))/(k+1) for k,c in enumerate(p))
def rational():
    p=F(3141592653589793,10**15); d=F(3,8); z=2*p*d
    cos=[F(0)]*33; sin=[F(0)]*34
    for j in range(17):
        cos[2*j]=(-1)**j*z**(2*j)/math.factorial(2*j)
        sin[2*j+1]=(-1)**j*z**(2*j+1)/math.factorial(2*j+1)
    # a(t) = w(t)*(t-1)/t. Formula bracket has factor t from sin and from cos.
    bracket=add(scale(add([F(1)],cos),F(1,4)),scale(sin[1:],1/(4*p*d)))
    base=mul([F(-1),F(1)],bracket)
    result=0
    for lo,hi,v in ((F(5,4),F(3,2),F(5,4)),(F(3,2),F(7,4),F(7,4))):
        result+=integral(mul([256*v*v,-512*v,F(256)],base),lo,hi)
    assert F(-396,10000)<result<F(-395,10000),float(result)
    err1=F(5**33,math.factorial(33)); err2=F(5**34,math.factorial(34))
    assert err1<F(1,10**12) and err2<F(1,10**12)
    return float(result),float(err1),float(err2)
def closed_profile():
    d=3/8
    a=lambda t:16*max(0,1-4*abs(t-1.5))**2*(1-1/t)
    F1=quad(lambda t:a(t)*(t/4*(1+np.cos(2*np.pi*d*t))+np.sin(2*np.pi*d*t)/(4*np.pi*d)),1.25,1.75,points=[1.5])[0]
    out=[]
    for N in (41,101,401,1001,5001):
        m=np.arange(2*N+1); t=m/N; f=(1+np.exp(2j*np.pi*d*t))/2; f[0]=0
        W=16*np.maximum(0,1-4*np.abs(t-1.5))**2
        a=W*(1-N/np.maximum(m,1))
        G=np.convolve(f,f)[:2*N+1]
        val=np.dot(a,np.real(np.conj(f)*G))/N**2
        out.append((N,val))
    assert abs(out[-1][1]-F1)<.0002
    return F1,out
def replicas():
    rng=np.random.default_rng(2027); err=0
    for B,L in ((3,5),(11,7),(17,41)):
        N=B*L; th=rng.uniform(0,2*np.pi,B)
        z=np.concatenate([(th+2*np.pi*j)/L for j in range(L)])
        p=np.exp(1j*np.outer(np.arange(2*N+1),z)).sum(1)
        q=np.exp(1j*np.outer(np.arange(2*B+1),th)).sum(1)
        target=np.zeros(2*N+1,complex); target[::L]=L*q
        err=max(err,np.max(abs(p-target))/N)
        p[0]=0;q[0]=0
        W=N*abs(p)**2+np.real(np.conj(p)*np.convolve(p,p)[:2*N+1])
        W0=B*abs(q)**2+np.real(np.conj(q)*np.convolve(q,q)[:2*B+1])
        tar=np.zeros(2*N+1);tar[::L]=L**3*W0
        err=max(err,np.max(abs(W-tar))/N**3)
    assert err<1e-10
    return err
if __name__=='__main__':
    print('negative certificate value, remainders',rational())
    print('two-atom signed profile continuum & finite clock checks',closed_profile())
    print('protected replica trace/Ward max relative error',replicas())
    print('PASS rational negative Ward sign, finite profile and exact zero-clock replica scaling')
