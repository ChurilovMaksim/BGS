#!/usr/bin/env python3
"""Finite recentered arithmetic subgroup, compatible low-residue gauge and gcd phase-coset controls.
No native semiclassical gap or asymptotic trace Gaussian simulation."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import random,math,json
import numpy as np

omega=-4

def center(x,K):return (x+K//2)%K-K//2

def marks(y,N):return [(y[i+2]-6*y[i+1]+y[i])%N for i in range(len(y)-2)]
def quadratic(y):
    d=len(y)-2
    return omega*(sum(y[i]*y[i+1] for i in range(2,d-1))-3*sum(y[i]**2 for i in range(2,d)))
def expanded(y,z,h):
    d=len(y)-2
    linear=sum(omega*(y[i-1]+y[i+1]-6*y[i])*z[i] for i in range(2,d))
    return linear+h*quadratic(z)
def Ncases():return [(9,3),(15,3),(21,3),(25,5),(27,3),(45,3),(45,5),(81,3),(81,9),(105,3),(105,5),(105,7),(225,3),(225,5),(225,9),(225,15)]

def shifted():
    ct=bad=0
    for N,h in Ncases():
        K=N//h;freqs=list(range(-K//2+1,K//2+1))
        for c,b in product(freqs,repeat=2):
            a=center(c-b,K);lift=c-a;assert (lift-b)%K==0 and c-lift==a;bad+=c-b!=a
            for u in (-K//2+1,-1,0,1,K//2,a):assert ((u+b-c)%K==0)==(u==a);ct+=1
    return ct,bad

def coords():
    rng=random.Random(741);ct=charges=anchors=0;worst=0.
    for N,h in Ncases():
        K=N//h
        for d in range(4,21):
            for _ in range(15):
                y=[0,0]+[rng.randrange(N) for _ in range(d-2)]+[0,0];anchor=d//2;fixed={0,1,d,d+1,anchor,anchor+1};free=[i for i in range(2,d) if i not in fixed];z=[0]*(d+2)
                for i in free:z[i]=rng.randrange(K)
                yy=[(a+h*b)%N for a,b in zip(y,z)];b0=marks(y,N);b1=marks(yy,N);assert all((x-v)%h==0 for x,v in zip(b0,b1));assert all(yy[i]==y[i] for i in fixed);ct+=d;anchors+=1
                Q0=quadratic(y);Q1=quadratic(yy);ex=expanded(y,z,h);assert (Q1-Q0-h*ex)%N==0;charges+=1
                coeff=[omega*(y[i-1]+y[i+1]-6*y[i]) for i in free];g=math.gcd(K,h,*coeff);assert (ex%g)==0
                for ell in range(K):assert ((ell*g)%K==0)==((ell*h)%K==0 and all((ell*a)%K==0 for a in coeff));charges+=1
    return ct,anchors,charges

def hist():
    rng=random.Random(532);cases=words=harm=nontrivial=0;worst=0.
    for N,h,d in ((9,3,7),(15,3,7),(21,3,6),(25,5,7),(27,3,6),(45,5,6),(81,9,6),(105,7,5),(225,15,5)):
        K=N//h
        for basetype in ('zero','random','g_multiple'):
            for anchored in (False,True):
                y=[0]*(d+2) if basetype=='zero' else [0,0]+[(rng.randrange(N)//math.gcd(h,K)*math.gcd(h,K) if basetype=='g_multiple' else rng.randrange(N)) for _ in range(d-2)]+[0,0]
                fixed={0,1,d,d+1};k=1
                if anchored and d>=4:
                    f=d//2;fixed|={f,f+1};k=2
                free=[i for i in range(2,d) if i not in fixed];assert len(free)==d-2*k;coeff=[omega*(y[i-1]+y[i+1]-6*y[i]) for i in free];g=math.gcd(K,h,*coeff);nontrivial+=g>1;M=max(0,(d-2)//3-2*(k-1));hist=np.zeros(K,dtype=np.int64);z=[0]*(d+2)
                for a in product(range(K),repeat=len(free)):
                    for i,b in zip(free,a):z[i]=b
                    ex=expanded(y,z,h)%K;assert ex%g==0;hist[ex]+=1;words+=1
                F=np.fft.fft(hist)/sum(hist)
                for ell in range(K):
                    if (ell*g)%K==0:assert abs(F[ell]-1)<1e-10
                    elif (ell*h)%K==0:assert abs(F[ell])<1e-10
                    else:assert abs(F[ell])<=3**(-M/2)+1e-10;worst=max(worst,float(abs(F[ell])/3**(-M/2)))
                    harm+=1
                for j in range(K):
                    if j%g:assert hist[j]==0
                    else:assert abs(hist[j]/sum(hist)*K/g-1)<=(K/g)*3**(-M/2)+1e-10
                cases+=1
    return cases,words,harm,nontrivial,worst

def gauss():
    rng=np.random.default_rng(814);ct=0;worst=0.
    for N,h in Ncases():
        K=N//h;a=np.arange(K)[:,None];b=np.arange(K)[None,:]
        for ell in range(1,K):
            c=math.gcd(ell*h,K)
            if c==K:continue
            L0,L1=(int(x) for x in rng.integers(0,K,size=2));Q=h*omega*(a*b-3*a*a-3*b*b)+L0*a+L1*b;S=np.mean(np.exp(2j*np.pi*((ell*Q)%K)/K));assert abs(S)**2<=c/K+1e-12;assert c*3<=K;ct+=1;worst=max(worst,abs(S)**2/(c/K))
    return ct,worst
if __name__=='__main__':
    a,b=shifted();c,d,e=coords();f,g,h,i,j=hist();k,l=gauss();print(json.dumps({'subgroup_recentered_cases':a,'naive_lift_failures':b,'compatible_low_mark_checks':c,'anchor_pairs':d,'cocycle_expansion_and_annihilator_cases':e,'phase_coset_histograms':f,'enumerated_high_coordinate_fibers':g,'exact_harmonics':h,'nontrivial_gcd_support_cases':i,'max_chain_fourier_ratio':j,'nonunit_pair_gauss_cases':k,'max_gauss_square_ratio':l,'status':'PASS'},sort_keys=True));print('PASS: narrow finite compatible coset and arithmetic controls; native gap remains analytic.')
