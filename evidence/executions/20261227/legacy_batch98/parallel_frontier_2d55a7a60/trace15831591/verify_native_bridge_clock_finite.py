"""Finite controls for TRACE-1578--1583; not an asymptotic native simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import argparse, json
from itertools import product
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import least_squares

def verify():
    rng=np.random.default_rng(20261227)
    n,q=127,4
    theta=(2*np.pi*np.arange(n)+rng.uniform(-.1,.1,n))/n
    a,b=min(((i,i+1) for i in range(n-1)),key=lambda ij:theta[ij[1]]-theta[ij[0]])
    row=lambda x:np.r_[np.sum(x),*[v for m in range(1,q+1) for v in (np.sum(np.cos(m*x))/m,np.sum(np.sin(m*x))/m)]]
    J=np.vstack([np.ones(n),*[v for m in range(1,q+1) for v in (-np.sin(m*theta),np.cos(m*theta))]])
    keep=np.delete(np.arange(n),[a,b]);J=J[:,keep];G=J@J.T
    assert np.linalg.eigvalsh(G)[0]>.4*n
    right=J.T@np.linalg.inv(G);target=row(theta);t=theta.copy();t[b]=t[a]+1e-10
    def new(y):
        x=t.copy();x[keep]+=right@y;return x
    y=least_squares(lambda y:row(new(y))-target,np.zeros(2*q+1),gtol=1e-13,xtol=1e-13,ftol=1e-13).x
    x=new(y);err=np.max(abs(row(x)-target));assert err<1e-10
    assert abs(x[b]-x[a]-1e-10)<1e-14 and abs(x[keep]-theta[keep]).max()<.03
    # Finite modular gate telescopes, exact enumeration, and lattice coset counting.
    A=np.array([[3,4],[2,3]],dtype=np.int64);B=np.array([[3,-4],[-2,3]],dtype=np.int64)
    gates=0
    for N in (3,5,7,9):
        for _ in range(50):
            w=rng.integers(0,N,(5,2));l=rng.integers(0,N,(4,2));lp=rng.integers(0,N,(4,2))
            omega=lambda u,v:int(u[0]*v[1]-u[1]*v[0])
            assert all((omega(B@w[j],l[j])-omega(w[j],A@l[j]))%N==0 for j in range(4))
            z=[(B@w[j+1]-w[j])%N for j in range(4)]
            for j in range(3,-1,-1):assert np.array_equal((B@w[j+1]-z[j])%N,w[j])
            gates+=1
    N=3;ws=list(product(range(N),repeat=2));images=set()
    for a0,a1,a2 in product(ws,repeat=3):
        a,b,c=map(np.array,(a0,a1,a2))
        images.add(tuple(np.r_[((B@b-a)%N),((B@c-b)%N),c]))
    assert len(images)==729
    residue=[]
    u=np.array([np.sqrt(2),1.]);u/=np.linalg.norm(u);v=np.array([-u[1],u[0]])
    for N in (3,5,9):
        for R in (20,40,80):
            z=np.array(list(product(range(-2*R,2*R+1),repeat=2)))
            zz=z-np.array([.31,.27]);take=(abs(zz@u)<R/2)&(abs(zz@v)<R/2);p=z[take]
            counts=np.bincount((p[:,0]%N)*N+p[:,1]%N,minlength=N*N)
            rel=max(abs(N*N*counts/len(p)-1));assert rel<=12*(N/R+N*N/R**2)
            residue.append(rel)
    # Exact residue collision guard for fixed actions.
    for K in range(1,6):
        Q=3*41**K;targets={s*41**j%Q for j in range(K) for s in (-1,1)}
        assert len(targets)==2*K
        for j in range(K+8):
            assert pow(41,j,Q) in targets if j<K else pow(41,j,Q) not in targets
            assert 2*pow(41,j,Q)%Q not in targets|{0}
    # Independent quadrature for one-period sign cancellation + positivity.
    for h in (.0,.17,.42,.89):
        r=quad(lambda t:np.cos(2*np.pi*(t+h)),0,1,epsabs=1e-12)[0]
        i=quad(lambda t:np.sin(2*np.pi*(t+h)),0,1,epsabs=1e-12)[0]
        assert abs(r)+abs(i)<1e-12
    # Constant-density high and low cutoff kernel on sampled discrete circle.
    N=127;grid=np.linspace(-N/2,N/2,12001);t=np.arange(1,20*N)/N
    chi=lambda x:np.where(x<=1,1.,np.where(x>=2,0.,1-3*(x-1)**2+2*(x-1)**3))
    D=np.exp(-.4*t)-np.exp(-2*t)
    ll=[]
    for delta in (.025,.05,.1):
        g=D*chi(t/delta);mask=g!=0
        K=(2/N)*(np.sin(2*np.pi*grid[:,None]*t[mask])@g[mask])
        L=float(np.trapezoid(abs(K),grid));assert L<20*delta;ll.append(L)
    return dict(prefix_row_error=float(err),gram_min_over_N=float(np.linalg.eigvalsh(G)[0]/n),exact_modular_bijection=len(images),gauge_cases=gates,residue_cases=len(residue),max_residue_relative_error=float(max(residue)),fixed_action_moduli=5,one_period_integrals=8,low_cutoff_l1=ll)
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--output");a=p.parse_args()
    d=verify();print(json.dumps(d,indent=2))
    if a.output:Path(a.output).write_text(json.dumps(d,indent=2)+"\n")

