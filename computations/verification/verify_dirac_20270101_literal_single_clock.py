"""Finite diagnostics for the single-date theorem; physical tower-tail not asserted."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from math import factorial
import json
import numpy as np


def exp_bounds(t):
    p=sum((t**j/F(factorial(j)) for j in range(19)),F()); rem=t**19/factorial(19)/(1-t/20)
    return p,p+rem

def renewal(U, w, T):
    v=np.sqrt(w); b=[]; q=[1+0j]; c=v.copy()
    ls=U.copy()
    for i in range(1,T+1):
        q.append(np.dot(w,ls)); ls*=U
        b.append(q[i]-sum(b[k-1]*q[i-k] for k in range(1,i)))
        c=U*c; val=np.vdot(v,c); c-=v*val
        assert abs(b[-1]-val)<2e-10
    return np.array(q),b[-1]

def main():
    tower=0
    for n in range(1,67):
        N=41**n; ts=[5*41**j for j in range(n)]; T=ts[-1]
        d2=1+16*n+64*sum(ts[min(i,j)] for i in range(n) for j in range(n))
        var=F(T*(N+d2),N*(N+1))-1
        assert var==F(6*N-78,41*(N+1))<F(6,41)
        assert F(T*d2,N*N)-1==F(1,41)-F(37,41*N); tower+=1
    invK=F(1,2)+(F(6,41)+F(6,35))/16
    bare=2/invK-3
    assert bare>F(847,1000)
    l,h=exp_bounds(F(5,4)); assert h<F(3491,1000) and (l-1)/(l+1)>F(554,1000)
    pp=F(22,7); t=F(5,41)
    high=4*pp*t*F(24914,100000)*h/F(5,4)/(1+F(35,41)*(l-1)/(l+1))
    low=4*pp*t*F(82,100000)*exp_bounds(F(1))[1]
    assert high<F(726,1000) and low<F(343,100000) and (bare-high)**2>F(14,1000) and (bare-low)**2>F(71,100)
    rng=np.random.default_rng(94231); nc=nsize=npoisson=nrank=transport=0; absdiff=0.; worstre=1.; maxj=0.
    for T in (2,3,5,7,9,13,16,19,23):
        z=np.exp(2j*np.pi*np.arange(T)/T); axis=np.arange(1,T)
        for mode in range(10):
            d=rng.integers(8,28,T) if mode%3 else np.full(T,8); d[0]+=rng.integers(1,10)
            if mode==7:d[-1]+=25
            N=sum(d); ids=np.repeat(np.arange(T),d); lam=z[ids]
            w=rng.dirichlet(np.ones(N)); W=np.bincount(ids,weights=w,minlength=T)
            q,b=renewal(lam,w,T); K=np.mean(1/(1+T*W)); assert b.real>=2/K-3-1e-10; worstre=min(worstre,b.real-2/K+3)
            G=q[(axis[:,None]-axis[None,:])%T]; A=np.tril(G); p=q[1:T]
            LHS=1-np.vdot(p,np.linalg.solve(A,p)); sc=2-np.vdot(p,np.linalg.solve(np.eye(T-1)+G,p))
            assert np.allclose(sc*K,1) and abs(LHS-b)<1e-9; nc+=1
            for u in (.12,.8,1.25,2.4):
                r=np.exp(-u/T); θ=np.linspace(0,2*np.pi,73,endpoint=False)
                P=(1-r*r)/abs(1-r*z[None,:]*np.exp(1j*θ[:,None]))**2; L=P@(d/N)
                assert np.min(L)>=T*np.min(d)/N*np.tanh(u/2)-1e-11
                for i in (0,T//2,T-1):
                    # exact marginal under size-biased Dirichlet weight, including shifted tooth
                    inv_beta=d/(d-1+(np.arange(T)==i)); assert max(inv_beta)<=8/7+1e-15
                    # Jensen bounds pointwise for fixed marks, then after marginal concavity
                    hh=P*(d/N)[None,:]/L[:,None]; beta=N*W/d
                    assert np.max(1/(1+P@W)-np.sum(hh/(1+L[:,None]*beta[None,:]),axis=1))<2e-14
                    assert np.max(np.sum(hh*inv_beta/(inv_beta+L[:,None]),axis=1)-1/(1+7*L/8))<2e-14
                    nsize+=len(θ)
                npoisson+=len(θ)
            dist=(np.full(N,.19*T/N) if mode==3 else (rng.normal(size=N)*2*np.pi/N if mode%2==0 else .7*(ids==0)*(rng.random(N)-.5)))
            z1=lam*np.exp(1j*dist); q1,b1=renewal(z1,w,T); r=np.exp(-1.25/T); theta=np.linspace(0,2*np.pi,1024,endpoint=False)
            zi=r*np.exp(1j*theta[:,None]);a=(1/(1-zi*lam))@w;c=(1/(1-zi*z1))@w
            est=r**-T*abs(np.mean((1/a-1/c)*np.exp(-1j*T*theta))); absdiff=max(absdiff,abs(est-abs(b1-b)))
            assert abs(est-abs(b1-b))<1e-8; transport+=1
            den=(1+np.sum((1-r*r)*w/abs(1-zi*lam)**2,axis=1)); rr=abs(1/a-1/c)*den-4*abs(c-a)
            assert max(rr)<1e-10; nrank+=len(theta);maxj=max(maxj,float(max(rr)))
    print(json.dumps(dict(exact_tower_variances=tower,folded_schur_chronology=nc,size_biased_jensen=nsize,comb_poisson=npoisson,pointwise_resolvents=nrank,transported_coefficients=transport,maximum_fourier_error=absdiff,minimum_schur_slack=worstre,maximum_resolvent_excess=maxj,bare_re_lower=float(bare),n32_transport_cost_up=float(low),n33_transport_cost_up=float(high),n32_probability_lower=float((bare-low)**2),n33_probability_lower=float((bare-high)**2)),sort_keys=True))
if __name__=='__main__':main()
