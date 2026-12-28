#!/usr/bin/env python3
"""Finite gauge coordinate and composite Gauss phase controls.
No simulation of native semiclassical design or asymptotic trace Gaussian law."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
import random,math,json
from collections import Counter
import numpy as np

C=((3,4),(2,3));v=(0,1);Cv=(4,3);omega0=-4

def add(a,b,n):return tuple((x+y)%n for x,y in zip(a,b))
def mul(k,a,n):return tuple(k*x%n for x in a)
def Cmul(a,n):return tuple(sum(C[i][j]*a[j] for j in range(2))%n for i in range(2))
def om(a,b):return a[0]*b[1]-a[1]*b[0]
def coord(x,y,n):return add(mul(x,v,n),mul(y,Cv,n),n)
def build(y,n):
    d=len(y)-2;x=[(y[i+1]-6*y[i])%n for i in range(d+1)];a=[coord(x[i],y[i],n) for i in range(d+1)];b=[(y[i+2]-6*y[i+1]+y[i])%n for i in range(d)];return x,a,b

def gamma_poly(y,n):
    d=len(y)-2
    return omega0*(sum(y[i]*y[i+1] for i in range(2,d-1))-3*sum(y[i]**2 for i in range(2,d)))%n
def gamma_tel(y,n):
    x,a,b=build(y,n);return sum(-om(Cmul(a[t],n),mul(b[t],v,n))*pow(2,-1,n) for t in range(len(b)))%n

def exact_coords():
    rng=random.Random(9261);ct=anchor=phase=0
    for n in (3,5,7,9,15,21,25,41):
        for d in range(2,22):
            for _ in range(20):
                y=[0,0]+[rng.randrange(n) for _ in range(d-2)]+[0,0];x,a,b=build(y,n);assert a[0]==a[d]==(0,0);assert all(add(Cmul(a[t],n),mul(b[t],v,n),n)==a[t+1] for t in range(d));ct+=d;assert gamma_poly(y,n)==gamma_tel(y,n);phase+=1
                for t in range(1,d):
                    # exact inverse basis with det(v,Cv) a unit
                    deti=pow(om(v,Cv)%n,-1,n);X=om(a[t],Cv)*deti%n;Y=om(v,a[t])*deti%n;assert (Y,(X+6*Y)%n)==(y[t],y[t+1]);anchor+=1
    return ct,anchor,phase

def gauss():
    rng=np.random.default_rng(413);cases=0;worst=0.;kernels=0
    for n in (3,5,7,9,15,21,25,27,35,41):
        x=np.arange(n)[:,None];y=np.arange(n)[None,:];units=[j for j in range(n) if math.gcd(j,n)==1]
        for _ in range(80):
            k=int(rng.integers(1,n));u=int(rng.choice(units));a,c,e,f=(int(z) for z in rng.integers(0,n,size=4));Q=a*x*x+c*y*y+u*x*y+e*x+f*y;S=np.mean(np.exp(2j*np.pi*((k*Q)%n)/n));g=math.gcd(k,n);assert np.count_nonzero((k*u*(x-y))%n==0)==n*g;assert abs(S)**2<=g/n+1e-12;assert g*3<=n;worst=max(worst,abs(S)**2/(g/n));cases+=1;kernels+=n*n
    return cases,kernels,worst

def hist():
    rng=random.Random(628);ct=words=harm=0;worst=0.
    for n,d in ((3,5),(3,7),(3,8),(3,11),(5,5),(5,7),(5,8),(7,6),(9,6),(15,5)):
        for anchored in (False,True):
            y=[0]*(d+2);fixed={0,1,d,d+1};k=1
            if anchored and d>=4:
                t=d//2;y[t]=rng.randrange(n);y[t+1]=rng.randrange(n);fixed|={t,t+1};k=2
            free=[i for i in range(2,d) if i not in fixed];assert len(free)==d-2*k;M=max(0,(d-2)//3-2*(k-1));selected=[]
            for a in range(2,d-2,3):
                if a+2>=d:break
                if a in free and a+1 in free:selected.append((a,a+1))
            assert len(selected)>=M
            Cnt=np.zeros(n,dtype=np.int64);A=set()
            for z in product(range(n),repeat=len(free)):
                for i,u in zip(free,z):y[i]=u
                ex=gamma_poly(y,n);Cnt[ex]+=1;_,aa,b=build(y,n);A.add(tuple(b));assert aa[0]==aa[d]==(0,0);words+=1
            assert len(A)==n**(d-2*k)==sum(Cnt);fourier=np.fft.fft(Cnt)/sum(Cnt);lim=3**(-M/2);assert max(abs(fourier[1:]))<=lim+1e-12;harm+=n-1;worst=max(worst,float(max(abs(fourier[1:]))/lim));ct+=1
    return ct,words,harm,worst

def coefficients():
    rng=np.random.default_rng(734);ct=0;worst=0.
    for n in (3,5,9,15,21,41):
        for _ in range(90):
            E=rng.choice(n,size=int(rng.integers(1,n+1)),replace=False);f=np.zeros(n);f[E]=1;fh=np.fft.fft(f)/n;assert np.sum(abs(fh))<=math.sqrt(len(E))+1e-12
            # Arbitrary large harmonic coefficient of a deterministic bare-moment unitary.
            q,r=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)));R=q*((np.diag(r)/abs(np.diag(r))).conj());u=rng.normal(size=n)+1j*rng.normal(size=n);u/=np.linalg.norm(u);v=R@u;g=np.exp(2j*np.pi*int(rng.integers(0,n))/n);ell=int(rng.integers(-10*n,10*n));sg=np.vdot(v,g*R@u);coeff=sg**ell if ell>=0 else sg.conjugate()**(-ell);e=abs(coeff-g**ell);assert e<=1e-10;worst=max(worst,e);ct+=1
    return ct,worst
if __name__=='__main__':
    a,b,c=exact_coords();d,e,f=gauss();g,h,i,j=hist();k,l=coefficients();print(json.dumps({'exact_gauge_transition_checks':a,'exact_anchor_pair_coordinates':b,'exact_scalar_cocycle_checks':c,'composite_pair_gauss_cases':d,'exact_kernel_count_pairs':e,'max_gauss_square_ratio':f,'closed_phase_histograms':g,'enumerated_closed_fiber_words':h,'exact_phase_fourier_modes':i,'max_chain_fourier_ratio':j,'phase_subset_and_growing_harmonic_cases':k,'max_matrix_coefficient_defect':l,'status':'PASS'},sort_keys=True));print('PASS: narrow finite arithmetic and coefficient identities; native analytic design remains separate.')
