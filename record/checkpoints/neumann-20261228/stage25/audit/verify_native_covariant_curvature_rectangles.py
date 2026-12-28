#!/usr/bin/env python3
"""Finite author checks for b4b0e3b9, not curvature coercivity."""
import os,sys
if sys.flags.optimize or os.environ.get("PYTHONOPTIMIZE","") not in ("","0"):
    raise SystemExit("REFUSED: optimized interpreter")
from pathlib import Path
import math,json,hashlib
import numpy as np
from scipy.linalg import expm
SHA="b4b0e3b93bbeb9d508931bb1bbc973069a0056581c6d229d6b69b94bdb8faf41"
def ck(q,m):
    if not q:raise RuntimeError(m)
def pr(a,b):
    return float(np.sqrt(max(0.,2*(1-abs(np.trace(a.conj().T@b)/len(a))))))
def cyclic_rectangles():
    # Finite same-leaf composition algebra with different noncommuting connection
    # edge matrices. Both real label paths end at the same cyclic base iff s=u mod p.
    rng=np.random.default_rng(12531297);n=0;nonzero=0
    for p in (3,7,11):
      d=3
      def U():
        Z=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        return np.linalg.qr(Z)[0]
      S=[U() for _ in range(p)];V=[U() for _ in range(p)]
      def path(A,b,t):
        out=np.eye(d,dtype=complex)
        if t>=0:
            for i in range(t):out=A[(b+i)%p]@out
        else:
            for i in range(-t):out=A[(b-i-1)%p].conj().T@out
        return out
      def W(b,s,u):return path(S,b,s).conj().T@path(V,b,u)
      for _ in range(160):
        b=rng.integers(p);s=rng.integers(-19,20);u=s+p*rng.integers(-2,3)
        a=rng.integers(-8,9);v=a+p*rng.integers(-2,3)
        wl=W(b,s,u);wk=W(b,a,v);wlk=W(b,s+a,u+v)
        sa=path(S,b,s);ua=path(V,b,u);wc=W((b+s)%p,a,v)
        ck(np.linalg.norm(wlk-sa.conj().T@wc@ua,2)<1e-12,"exact two-leaf composition")
        A1=path(V,b+s,v)@sa;B1=path(S,b+a,s)@path(V,b,v)
        A2=path(V,b+a,u)@path(S,b,a);B2=path(S,b+u,a)@ua
        # Compare trace overlap squared rather than subtracting rounded sqrt near zero.
        ov=lambda x,y:abs(np.trace(x.conj().T@y)/d)
        ck(abs(ov(wlk,wk@wl)-ov(A1,B1))<1e-12,"true stable long rectangle identity")
        ck(abs(ov(wlk,wl@wk)-ov(A2,B2))<1e-12,"true unstable long rectangle identity")
        ck(pr(wl@wk,wk@wl)<=pr(A1,B1)+pr(A2,B2)+1e-6,"projective triangle")
        for A,B in ((A1,B1),(A2,B2)):
            C=B.conj().T@A;Ad=np.kron(C.conj(),C)
            z=np.linalg.norm(Ad-np.eye(d*d),"fro")**2/(d*d)
            ck(abs(z-2*(1-abs(np.trace(C)/d)**2))<1e-12,"exact adjoint normalized HS energy")
            if z>.1:nonzero+=1
        n+=1
    return dict(relative_rectangles=n,noncentral_controls=nonzero,verified_error_bound=1e-12)
def smooth_stokes():
    # Explicit smooth periodic noncommuting connection on trivial 2D bundle.
    # This is solely a finite numerical control of the ODE rectangle inequality.
    X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex)
    f=lambda y:.45*np.sin(2*np.pi*y)+.21
    g=lambda x:.31*np.cos(2*np.pi*x)-.14
    fp=lambda y:.9*np.pi*np.cos(2*np.pi*y)
    gp=lambda x:-.62*np.pi*np.sin(2*np.pi*x)
    rng=np.random.default_rng(2141);count=0;nonzero=0
    for _ in range(80):
        a,b=rng.uniform(-1,1,2);s,u=rng.uniform(-.45,.45,2)
        S=lambda y,t:expm(1j*t*f(y)*X)
        U=lambda x,t:expm(1j*t*g(x)*Y)
        p=U(a+s,u)@S(b,s);q=S(b+u,s)@U(a,u)
        defect=np.linalg.norm(p-q,"fro")/np.sqrt(2)
        xx=a+s*(np.arange(100)+.5)/100;yy=b+u*(np.arange(100)+.5)/100
        x,y=np.meshgrid(xx,yy,indexing="ij")
        C=1j*gp(x)[...,None,None]*Y-1j*fp(y)[...,None,None]*X+(f(y)*g(x))[...,None,None]*(X@Y-Y@X)
        integ=float(np.mean(np.linalg.norm(C,axis=(-2,-1)))/np.sqrt(2)*abs(s*u))
        ck(defect<=integ+3e-4,"normalized HS nonabelian Stokes")
        if defect>.001:nonzero+=1
        count+=1
    return dict(smooth_ODE_rectangles=count,nonzero_curvature_controls=nonzero,quadrature_slack=3e-4)
def bracket_covariance():
    rng=np.random.default_rng(2142);n=0
    for d in (2,4,9,17):
      for _ in range(24):
        eps=.002;A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));B=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        A=(A+A.conj().T)/2;B=(B+B.conj().T)/2
        C=[];D=[]
        for j in range(11):
            a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));a=(a+a.conj().T)/2
            b=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d));b=(b+b.conj().T)/2
            C.append(A+eps*a/max(np.linalg.norm(a,2),1e-30));D.append(B+eps*b/max(np.linalg.norm(b,2),1e-30))
        p=rng.random(11);p/=p.sum();c=sum(x*y for x,y in zip(p,C));d0=sum(x*y for x,y in zip(p,D))
        br=lambda x,y:x@y-y@x
        lhs=sum(w*br(x,y) for w,x,y in zip(p,C,D))-br(c,d0)
        rhs=sum(w*br(x-c,y-d0) for w,x,y in zip(p,C,D))
        ck(np.linalg.norm(lhs-rhs,2)<1e-11,"noncommuting covariance identity")
        ck(np.linalg.norm(lhs,2)<8.01*eps*eps,"quadratic mollifier commutator error")
        n+=1
    return dict(mean_commutator_tests=n,covariance_error_upper_bound=1e-11)
def main():
    source=Path(__file__).with_name("native_noncentral_rectangles_and_quantitative_covariant_curvature.md")
    if source.is_file():ck(hashlib.sha256(source.read_bytes()).hexdigest()==SHA,"wrong present source")
    return dict(status="PASS",source_sha256=SHA,scope="finite same-leaf signed connection algebra and projective/adjoint norms; toy smooth ODE Stokes and nonlinear commutator covariance; no native curvature coercivity",geometry=cyclic_rectangles(),stokes=smooth_stokes(),covariance=bracket_covariance())
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
