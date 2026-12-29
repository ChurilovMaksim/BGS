"""Finite smooth-word expansion and joint prefix fit controls only."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from math import pi, factorial, sqrt
from random import Random
import json
from pathlib import Path
import sys
import numpy as np
import scipy.linalg as la


def W(n,k):
    a,b=k;j=np.arange(n);M=np.zeros((n,n),complex);M[j,(j+a)%n]=np.exp(1j*pi*a*b/n+2j*pi*b*j/n);return M


def wexp(n,terms,J):
    # Actual matrix power series and independent integer-label convolution.
    D={(0,0):1+0j};S=dict(D)
    for r in range(1,J+1):
        E={}
        for (u,v),x in D.items():
            for (p,q),a in terms.items():
                k=(u+p,v+q)
                # Displayed modulation-shift convention gives commutator
                # product phase +pi i (u q-v p)/n.
                E[k]=E.get(k,0)+x*a*np.exp(1j*pi*(u*q-v*p)/n)*1j/r
        D=E
        for k,c in D.items():S[k]=S.get(k,0)+c
    return S,sum(c*W(n,k) for k,c in S.items())


def finite_trace_controls():
    rng=np.random.default_rng(20261229);count=0;worst=0.;bounds=0
    for n in (5,9,13,21,35,41):
        terms={(1,0):.08+.02j,(-1,0):.08-.02j,(0,1):.05-.03j,(0,-1):.05+.03j,(0,0):.1+0j}
        A=sum(c*W(n,k) for k,c in terms.items());assert np.linalg.norm(A-A.conj().T)<1e-12
        coeffs,exp_series=wexp(n,terms,12)
        assert sum(abs(c) for c in coeffs.values())<=np.exp(sum(abs(a) for a in terms.values()))+1e-12
        assert np.linalg.norm(exp_series-la.expm(1j*A))<1e-11
        count+=1
        # Any unitary background: exact trace single insertions and controlled
        # second order operator Taylor remainder at h fixed.
        G=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));Q,R=np.linalg.qr(G);Q=Q*(np.diag(R)/np.abs(np.diag(R)))
        B=la.expm(1j*A)@Q; residual=la.expm(1j*A/n)
        M=la.norm(A,2)
        for h in range(1,8):
            true=np.trace(np.linalg.matrix_power(residual@B,h))-np.trace(np.linalg.matrix_power(B,h))
            leading=1j*h/n*np.trace(A@np.linalg.matrix_power(B,h))
            err=abs(true-leading)
            # generic exact exponential operator norm remainder:
            # h times Taylor eta²M²/2 + multi-insertion term via binomial.
            cap=n*(h*(M/n)**2/2+(np.exp(h*M/n)-1-h*M/n))
            assert err<=cap+2e-12
            worst=max(worst,float(err/max(cap,1e-30)));bounds+=1
    return {'smooth_weyl_exponential_controls':count,'exact_trace_single_insertion_bounds':bounds,'max_trace_remainder_ratio':worst}


def reservoir_joint():
    rng=np.random.default_rng(7);cases=0;errs=[];fits=[]
    J=3
    for N in (81,201,401,801,1601):
        r0=int(N**.7);x=np.arange(r0)*2*pi/r0
        def q(x):return np.array([np.ones_like(x),*sum(([-np.sin(h*x),np.cos(h*x)] for h in range(1,J+1)),[])])
        def v(x):return np.array([x,*sum(([np.cos(h*x)/h,np.sin(h*x)/h] for h in range(1,J+1)),[])])
        q0=q(x);v0=v(x)
        t0=(rng.normal(size=2*J)+0.)*N**-.55*.1
        t0=np.r_[0,t0]
        # scaled synthetic interfamily trace differences O(N^-1+delta),
        # reservoir normalization by r0, exact common fitting map.
        t1=t0+np.r_[0,rng.normal(size=2*J)*N**-.8/r0]
        def fit(t):
            c=np.zeros(2*J+1)
            for _ in range(8):
                xx=x+c@q0;res=np.mean(v(xx)-v0,axis=1)-t
                jac=q(xx)@q0.T/r0;c-=np.linalg.solve(jac,res)
            err=np.max(np.abs(np.mean(v(x+c@q0)-v0,axis=1)-t));assert err<1e-12
            return c,err
        c0,e0=fit(t0);c1,e1=fit(t1);errors=max(e0,e1);errs.append(float(errors))
        assert np.linalg.norm(c1-c0)<=4*np.linalg.norm(t1-t0)+1e-12
        discrepancy=N/(2*pi)*np.max(np.abs((c1-c0)@q0))
        cap=N/(2*pi)*sqrt(J+1)*4*np.linalg.norm(t1-t0)
        assert discrepancy<=cap+1e-10
        fits.append([N,float(discrepancy),float(cap)]);cases+=1
    return {'same_reservoir_pair_fits':cases,'max_fit_error':max(errs),'unfolded_max_vs_inverse_bound':fits}


def main():
    r={'trace':finite_trace_controls(),'joint':reservoir_joint(),'status':'PASS (finite controls only)'};data=json.dumps(r,sort_keys=True,indent=2)+'\n'
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
if __name__=='__main__':main()
