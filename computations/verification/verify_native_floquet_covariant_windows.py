#!/usr/bin/env python3
"""Finite author checks, e9a4ea26. Not a joint native coercivity theorem."""
import sys,os
if sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise SystemExit("REFUSED: optimized interpreter")
from fractions import Fraction as F
from pathlib import Path
import math,hashlib,json
import numpy as np
from scipy.linalg import expm
SHA="e9a4ea260edfc160faf51954c6a690922e801aa21c04c9c43b571a3bb9d04338"
def ck(q,m):
    if not q:raise RuntimeError(m)
def density_checks():
    B=((3,2),(4,3));Bi=((3,-2),(-4,3));n=0
    for A in (B,Bi):
      for den in (17,41,103):
       delta=F(1,den);c=7
       for i in range(-10,11):
        for j in range(-10,11):
            x=(delta*i/20,delta*j/20)
            y=tuple(sum(A[k][l]*x[l] for l in range(2)) for k in range(2))
            ck(max(map(abs,y))<=c*delta/2,"forward/inverse accepted kernel pushforward")
            for ds,db in ((F(1,2),F(2)),(F(7,8),F(11,10)),(F(2),F(1,2))):
                # conservatively replace λ by 6; normalized exact density ratio bound
                ck(F(6)*c*c*db/ds<=24*c*c,"density normalization payoff")
            n+=1
    return n
B=np.array([[3.,2.],[4.,3.]])
Bi=np.array([[3.,-2.],[-4.,3.]])
def chart(n,tau,y):
    i,j=np.meshgrid(np.arange(n),np.arange(n),indexing='ij')
    M=np.exp(2j*np.pi*((-pow(8,-1,n)*(3*i*i-2*i*j+3*j*j))%n)/n)/np.sqrt(n)
    v=B@np.asarray(y);q=np.arange(n)/n+v[1]/n;dp=-v[0]/n
    rr=lambda x:(1-np.cos(14*np.pi*x))*(1+np.cos(2*np.pi*x))
    A=np.diag((np.cos(14*np.pi*q)+rr(q)*(.1+np.sin(2*np.pi*q)/100)-.1).astype(complex))
    a=(-3-4j)/1000*rr(q+(1+1/n)/2)*np.exp(2j*np.pi*dp)
    x=np.arange(n);A[x,(x+1)%n]+=a;A[(x+1)%n,x]+=a.conjugate()
    return expm(1j*n*tau*A)@M
def native_covariance():
    lam=3+2*np.sqrt(2);maxerr=0.;nn=0
    for n in (5,9):
      for tau in (.007,.021):
       for direction in (1,-1):
        C=B if direction==1 else Bi;v=np.array([1.,-direction*np.sqrt(2)])
        A=lambda y:chart(n,tau,y) if direction==1 else chart(n,tau,Bi@y).conj().T
        for t,y in ((.7,np.array([.31,-.27])),(-17.,np.array([.05,.17])),(131.,np.array([-.31,.14]))):
            d=t*v
            p=np.eye(n,dtype=complex);q=p.copy();p2=p.copy();q2=p.copy()
            y0=y.copy();y1=y+d;z0=C@y;z1=C@(y+d)
            a0=A(y0);a1=A(y1)
            p=a0@p;q=a1@q;y0=C@y0;y1=C@y1
            for k in range(7):
                aa=A(z0);bb=A(z1);p2=aa@p2;q2=bb@q2;z0=C@z0;z1=C@z1
                p=A(y0)@p;q=A(y1)@q;y0=C@y0;y1=C@y1
                err=np.linalg.norm(q2.conj().T@p2@a0-a1@q.conj().T@p,2)
                ck(err<1e-10,"exact signed one-step relative product covariance")
                maxerr=max(maxerr,float(err));nn+=1
    return dict(relative_covariances=nn,max_error=maxerr)
def spectral_checks():
    rng=np.random.default_rng(1281253);maxerr=0.;n=0
    for k in range(60):
        a=rng.uniform(-12,12,120);p=rng.random(120);p/=p.sum()
        v=2*np.dot(p,1-np.sinc(a/np.pi))
        x=np.linspace(-1,1,4097);f=2*(1-np.cos(x[:,None]*a[None,:]))@p
        z=float(np.trapezoid(f,x)/2)
        err=abs(z-v);maxerr=max(maxerr,err)
        ck(err<1.5e-6,"sinc energy integral")
        ck(sum(p[abs(a)>=1])<=v/(2*(1-math.sin(1)))+1e-12,"sinc outside window")
        n+=1
    lam=3+2*np.sqrt(2)
    a=np.array([lam**k for k in range(-40,41)])
    z=np.zeros(81);z[10:71]=np.sin(np.pi*np.arange(1,62)/62);z/=np.linalg.norm(z)
    q=np.linalg.norm(np.roll(z,1)-z);t0=lam**(-36)
    maxslack=0.;nn=0
    for j in range(1,8):
      for t in np.linspace(-t0,t0,100):
        v=np.linalg.norm((np.exp(1j*t*a)-1)*z)
        w=np.linalg.norm((np.exp(1j*t*lam**j*a)-1)*z)
        ck(w<=v+2*j*q+1e-12,"exact no-wrap dilation telescope")
        maxslack=max(maxslack,max(0.,w-v-2*j*q));nn+=1
    return dict(sinc_checks=n,max_integral_error=maxerr,dilation_tests=nn,max_dilation_excess=maxslack)
def rough_rectangle():
    sigma_x=np.array([[0,1],[1,0]],complex)
    sigma_y=np.array([[0,-1j],[1j,0]],complex)
    rec=[]
    for n in (128,256,512):
        x=np.arange(n)/n;X,Y=np.meshgrid(x,x,indexing='ij')
        def f(t):
            d=abs((t+.5)%1-.5);r=np.zeros_like(d);m=d>0;r[m]=d[m]*np.log(2/d[m]);return r
        fs=f(Y);fu=f(X-.173)
        W=np.stack([np.exp(2j*np.pi*(X+2*Y)),(.4+.3j)*np.exp(2j*np.pi*(2*X-Y))],axis=-1)
        V=np.stack([(.7-.2j)*np.exp(2j*np.pi*(X+2*Y)),np.exp(2j*np.pi*(2*X-Y))],axis=-1)
        mult=lambda H,z:np.einsum("ab,xyb->xya",H,z)
        A=lambda z,d,i:(-2*np.pi*np.array(d)[None,None,:])*z+(fs if i==0 else fu)[...,None]*mult(sigma_x if i==0 else sigma_y,z)
        inner=lambda a,b:np.vdot(a,b)/n**2
        weak=inner(A(V,(1,2),0),A(W,(2,-1),1))-inner(A(V,(2,-1),1),A(W,(1,2),0))
        def G(z,k,i):
            h=k/n;d=fs if i==0 else fu;pa=sigma_x if i==0 else sigma_y
            zz=np.roll(z,k,axis=i)
            return np.cos(h*d)[...,None]*zz+1j*np.sin(h*d)[...,None]*mult(pa,zz)
        h=1/n
        R=G(G(G(G(W,-1,1),-1,0),1,1),1,0)
        err=abs(inner(V,(R-W)/(h*h))+weak)
        # Uniform small-rectangle pointwise norm difference is O(h²log 1/h);
        # test the action on both basis columns as. genuine multiplication.
        worst=0.
        for j in range(2):
            C=np.zeros_like(W);C[...,j]=1
            r=G(G(G(G(C,-1,1),-1,0),1,1),1,0)-C
            worst=max(worst,float(np.max(np.linalg.norm(r,axis=-1)))/(h*h*math.log(2/h)))
        ck(worst<10,"rough transverse rectangle operator tariff")
        rec.append(dict(n=n,weak_rectangle_error=float(err),scaled_fiber_norm=worst,weak_magnitude=float(abs(weak))))
    ck(rec[-1]["weak_rectangle_error"]<rec[0]["weak_rectangle_error"]+1e-5 and rec[-1]["weak_rectangle_error"]<.03,
       "weak distributional rectangle limit")
    return rec
def main():
    source=Path(__file__).with_name("native_long_leaf_floquet_compatibility_and_covariant_spectral_windows.md")
    if source.is_file():ck(hashlib.sha256(source.read_bytes()).hexdigest()==SHA,"wrong present source")
    return dict(status="PASS",source_sha256=SHA,scope="finite exact kernel pushforward, true relative native chart covariance stress, sinc/dilation finite guards, rough noncommuting connection weak rectangle (toy, not native curvature lower bound)",pushforwards=density_checks(),native_covariance=native_covariance(),spectral=spectral_checks(),rough_rectangle=rough_rectangle())
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
