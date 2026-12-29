"""Finite two-saddle model, anisotropic Fourier-shell Gram, sign adversaries.
Controls are synthetic; they do not prove the uniform W6 analytic input."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from cmath import exp as ce
from fractions import Fraction as Q
from itertools import product
from math import ceil, cos, exp, floor, lgamma, log, pi, sin, sqrt
import json


def poisson_pmf(m):
    if m==0:return 0,[1.]
    k=int(m)
    p=exp(-m+k*log(m)-lgamma(k+1));down=[p];q=p;l=k
    while l>0 and (q>2e-18 or l>m):
        q*=l/m; l-=1;down.append(q)
    up=[];j=k;q=p
    while q>2e-18:
        j+=1;q*=m/j;up.append(q)
    vals=down[::-1]+up;s=sum(vals)
    assert abs(s-1)<5e-11
    return l,[v/s for v in vals]


def linear_terms(P):
    x=1+0j;v=[x]
    for h in range(1,111):
        x*=1j*P/h;v.append(x)
        if abs(x)<1e-18 and h>abs(P)+4:break
    return v


def kernel(A,B,n):
    if n==0:return B-A
    return (sin(pi*n*B)-sin(pi*n*A))/(pi*n)


def shell_sampler(ell,C,L,grid=241):
    # Direct Taylor convolution of exp(i phi z+S(z^2-1)); independently
    # aggregate exact per-cardinality coefficients before Fourier inversion.
    A=.5;B=1.;out={k:0. for k in (-2,-1,0,1,2,3,4,5,6)}
    gram=0.; cross=0.;pop=0
    for v in range(grid):
        th=(v+.5)/grid;S=.5*ell*th*th
        lo,p=poisson_pmf(S)
        pref=[0.]
        for s in p:pref.append(pref[-1]+s)
        def cdf(k):
            return 0. if k<lo else 1. if k>=lo+len(p)-1 else pref[k-lo+1]
        f=0j;g=0j;hi=floor(ell);low=ceil(ell*A*A)
        for t,term in enumerate(linear_terms(pi*th*(C-L))):
            a=(low-1-t)//2;b=(hi-t)//2
            f+=term*(cdf(b)-cdf(a));g+=term*cdf(a)
        for n in out:
            out[n]+=(ce(1j*pi*th*(L-n))*f).real/grid
        gram+=abs(f)**2/grid;cross+=(f*g.conjugate()).real/grid
        pop+=len(p)
    return out,gram,cross,pop


def signed_shell_tests():
    total=masses=grams=neg=0;worst=[];mixed=0;wrong=0
    for ell in (32,128,512,2048,8192):
        ws=0.;full={}
        for C in (0,1,2,4):
            out,G,H,pop=shell_sampler(ell,C,.25)
            for n,v in out.items():
                target=kernel(.5,1,C-n)
                ws=max(ws,abs(v-target));total+=1
                assert abs(v-target)<3.2/sqrt(ell)
            assert abs(G-.5)<5/sqrt(ell) and abs(H)<5/sqrt(ell)
            masses+=pop;grams+=2;full[C]=out[1]
            if C==0 and ell>=128:
                assert out[1]<-.23;neg+=1
                # Linear marker radius j/ell would select theta>=sqrt(.5)
                # instead of the true theta>=.5. At fine scales it is refuted.
                if ell>=2048:
                    assert abs(out[1]-kernel(sqrt(.5),1,1))>.04;wrong+=1
            if C==1:assert out[1]>.22
        for C in (1,2,4):
            a=.25/C;val=(1-a)*full[0]+a*full[C]
            if ell>=128:assert val<-.09
            assert val<=-(1-.25)/pi+.25/2+3.2/sqrt(ell)
            mixed+=1
        worst.append(round(ws,8))
    return dict(count_channel_coefficients=total,paired_Gram_controls=grams,
                conditional_Poisson_mass_entries=masses,unconditional_negative_mixtures=mixed,
                observed_negative_fixed_gap_channels=neg,linear_radius_counterexamples=wrong,
                uniform_kernel_errors=worst)


def scalar_void_signature(ell,C,L,grid):
    # No readout n appears in this void coefficient vector; recover all n later.
    arr=[0.]*(2*ell+300)
    for k in range(grid):
        th=(k+.5)/grid;lo,pk=poisson_pmf(.5*ell*th*th)
        w=ce(1j*pi*th*L)/grid
        for h,term in enumerate(linear_terms(pi*th*(C-L))):
            v=(w*term).real
            for i,p in enumerate(pk):
                j=2*(lo+i)+h
                assert j<len(arr)
                arr[j]+=v*p
    return arr


def void_tomography():
    tests=adversaries=0;maxes=[]
    for ell in (64,256,1024):
        worst=0.
        for C in (0,1,2,3):
            arr=scalar_void_signature(ell,C,.25,113)
            assert abs(sum(arr)-(C==0))<1e-7
            for n in range(5):
                val=(1 if n==0 else 2)*sum(v*cos(pi*n*sqrt(j/ell)) for j,v in enumerate(arr))
                err=abs(val-(n==C));worst=max(worst,err)
                assert err<12*(1+n)/sqrt(ell);tests+=1
            if C in (0,2):
                k=-1 if C==0 else 1
                assert kernel(.5,1,k)<0
                assert sum(abs(v) for v in arr)>=abs(sum(arr))
                if C==0 and min(arr)<0:adversaries+=1
        maxes.append(round(worst,8))
    assert maxes[-1]<maxes[0]/3
    return dict(single_void_sequence_recovered_count_tests=tests,tomography_worst_errors=maxes,
                unsigned_substitution_counterexamples=adversaries)


def multivariate_Gram():
    # Discrete Fourier model, exact periodic quadrature as a finite unitary DFT.
    M=9;nodes=list(product(range(-4,5),repeat=2));nf=len(nodes)
    th=[(2*a/M,2*b/M) for a,b in nodes]
    q=lambda x,y:sqrt((x*x+(x-y)**2+y*y)/4)
    masks=[[A<=q(x,y)<B for x,y in th] for A,B in ((0,.45),(.45,.9),(0,.9),(.25,.68))]
    other=[sqrt(.5*(x*x+y*y))<.45 for x,y in th]
    wrong=sum(i!=j for i,j in zip(masks[0],other))
    assert wrong>0
    chans=grams=0
    for c in ((0,0),(0,1),(2,3),(-1,4)):
        coeff=[];base=[]
        for mask in masks:
            a=[]
            for n in nodes:
                z=sum(ce(1j*pi*(x*(c[0]-n[0])+y*(c[1]-n[1])))
                      for (x,y),ok in zip(th,mask) if ok)/nf
                assert abs(z.imag)<2e-13;a.append(z.real);chans+=1
            coeff.append(a)
        for i,j in product(range(len(masks)),repeat=2):
            expected=sum(a and b for a,b in zip(masks[i],masks[j]))/nf
            assert abs(sum(a*b for a,b in zip(coeff[i],coeff[j]))-expected)<3e-13;grams+=1
    # Rational exact Gram lower bound for adjacent asymmetric jump Gram.
    rational=0
    for a,b in product(range(-7,8),repeat=2):
        g=Q(a*a+(a-b)**2+b*b,4)
        assert 4*g>=a*a+b*b and (g==0)==(a==b==0);rational+=1
    return dict(multivariate_anisotropic_count_channels=chans,independent_full_DFT_Gram=grams,
                misclassified_shared_endpoint_nodes=wrong,exact_rational_jump_Grams=rational)


def main():
    return dict(scope="finite synthetic checks and counterexamples; no native void probability or BGS limit",
                **signed_shell_tests(),**void_tomography(),**multivariate_Gram())
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
