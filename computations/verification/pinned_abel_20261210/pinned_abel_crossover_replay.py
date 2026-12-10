#!/usr/bin/env python3
"""Finite dense diagnostic for the varying-coupling Abel crossover (not the pin).
Default r=5,7,9 correspond to N=41,239,1393. Bound memory by one Poisson
block and release dense U after eigensolve. No limit is certified by this test.
"""
import argparse,json,math
import numpy as np
from scipy import linalg,sparse,integrate,special
from scipy.sparse.linalg import expm_multiply
from pinned_abel_sparse_replay import pell

def check(p,msg):
    if not p:
        raise ArithmeticError(msg)

def matrices(n):
    j=np.arange(n)
    c=np.cos(14*np.pi*j/n)
    R=(1-c)*(1+np.cos(2*np.pi*j/n))
    diag=c+(R/10)+(R*np.sin(2*np.pi*j/n)/100)-.1
    inv2,inv8=pow(2,-1,n),pow(8,-1,n)
    rows=[j]; cols=[j]; data=[diag]
    for ell in (-1,1):
        rows.append(j);cols.append((j+ell)%n)
        data.append((-3-4j*ell)*R[(j+inv2*ell)%n]/1000)
    A=sparse.coo_matrix((np.concatenate(data),(np.concatenate(rows),np.concatenate(cols))),shape=(n,n)).tocsr()
    zz=np.exp(2j*np.pi*j/n)
    x=j[:,None];y=j[None,:]
    M=zz[(-inv8*(3*x*x-2*x*y+3*y*y))%n]/math.sqrt(n)
    return A,M

def scaled_pair(z,r,s,lag=1):
    n=len(z); q=np.exp(-2*s*lag/n)
    z=z**lag
    # Entire Poisson sum, not a cut-off in time. Keep pair memory at O(128 N).
    h=sum(np.sum(1/np.abs(1-q*part[:,None]*z[None,:].conj())**2)
          for part in np.array_split(z,max(1,(n+127)//128)))
    return (r/n)*((1-q*q)*h/(2*n*n)-.5)

def limit(s,k):
    sig2=1650797/4000000
    integral,err=integrate.quad(lambda u:math.exp(-2*s*u-sig2*k*k*u*u),0,np.inf,epsabs=1e-13)
    formula=1/(2*s) if k==0 else math.sqrt(math.pi)/(2*abs(k)*math.sqrt(sig2))*special.erfcx(s/(abs(k)*math.sqrt(sig2)))
    check(abs(formula-integral)<1e-12,"Gaussian integral")
    return formula

def case(r,kappas):
    n=pell(r)
    A,M=matrices(n)
    # Complex Schur avoids using arbitrary nonorthogonal repeated-eigenvalue
    # eigenvectors; the off-diagonal check verifies the numerical clock.
    T,V=linalg.schur(M,output='complex',check_finite=False)
    W=np.diag(T).copy()
    check(np.max(np.abs(T-np.diag(W)))<1e-11 and np.max(np.abs(abs(W)-1))<2e-12,"bare Schur")
    levels=np.rint(np.angle(W/W[0])*r/(2*np.pi)).astype(int)%r
    g=lambda j:W[0]*np.exp(2j*np.pi*j/r)
    check(np.max(np.abs(W-g(levels)))<3e-12,"clock label")
    x=np.empty(n)
    moments=[]
    for j in range(r):
        wh=np.flatnonzero(levels==j)
        basis=V[:,wh]
        mat=basis.conj().T@(A@basis)
        xx=linalg.eigvalsh((mat+mat.conj().T)/2,check_finite=False)*math.sqrt(r)
        x[wh]=xx
        moments.append(float(np.mean(xx*xx)))
    del T,V
    out=[]
    for k in kappas:
        t=k*math.sqrt(r)/n   # t=N*tau, tau=k*sqrt(r)/N^2
        approx=g(levels)*np.exp(1j*k*x/n)
        if k:
            UM=expm_multiply(1j*t*A,M)
            u=linalg.eigvals(UM,overwrite_a=True,check_finite=False)
        else:
            u=W.copy()
        check(np.max(np.abs(abs(u)-1))<1e-11,"unitary spectrum residual")
        # Normalization to the circle corrects only numerical radial roundoff.
        ov=scaled_pair(u/np.abs(u),r,1.)
        av=scaled_pair(approx/np.abs(approx),r,1.)
        clock=scaled_pair(u/np.abs(u),r,1.,lag=r)
        check(-1e-10 <= clock <= ov+1e-10,"nonnegative clock/off-clock decomposition")
        q=math.exp(-2/n)
        # Uniform analytic one-step bound and Abel telescoping, using ||A||<2.
        bound=(r/n)*2*q/(1-q)**2*(2*r-1)*4*t*t
        check(abs(ov-av)<bound+1e-10,"normal form bound")
        out.append({'r':r,'N':n,'kappa':k,'scaled_Abel_actual':float(ov),
                    'scaled_Abel_commuting':float(av),'scaled_Abel_clock':float(clock),
                    'scaled_Abel_off_clock':float(ov-clock),'Gaussian_limit':float(limit(1.,k)),
                    'minmax_block_second_moment':[min(moments),max(moments)]})
    return out

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--indices',type=int,nargs='+',default=[5,7,9])
    a.add_argument('--kappas',type=float,nargs='+',default=[0.,0.5,1.])
    ns=a.parse_args()
    if any(k not in (5,7,9) for k in ns.indices) or any(abs(z)>3 for z in ns.kappas):
        a.error("finite resource cap: r in {5,7,9}, |kappa|<=3")
    for r in ns.indices:
        for x in case(r,ns.kappas):
            print(json.dumps(x),flush=True)
