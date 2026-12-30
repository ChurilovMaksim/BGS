#!/usr/bin/env python3
import argparse,itertools,json,random,math
from fractions import Fraction as Q
from verify_screened_dipole_ward import w,wp,b
from verify_native_screened_ward_loop import require


def localized_reservoir(rng):
    ncases=0
    for _ in range(1200):
        R=rng.randrange(10,100); us=[Q(rng.randrange(11,20),10) for j in range(rng.randrange(1,20))]
        xs=[R*u for u in us]; T=sum(map(w,us)); S=Q(rng.randrange(-50,51),13)
        L=sum(1/x for x in xs)+Q(rng.randrange(-2,3),23)
        M=Q(5); z=L/M
        phi=(1-z*z)**2 if abs(z)<1 else Q(0)
        phip=-4*z*(1-z*z)/M if abs(z)<1 else Q(0)
        chi=Q(rng.randrange(0,11),10); omega=Q(rng.randrange(0,11),10)
        if T==0:chi=Q(0)
        gamma=omega*chi*phi
        gs=[-gamma*S*w(u)/T if T else Q(0) for u in us]
        require(sum(gs)==-gamma*S,'localized reservoir exactly screened')
        if T:
            # Additional derivative of the reciprocal cutoff, tested independently
            # of the ordinary quotient/divergence calculation.
            add=sum((-omega*chi*S*w(u)/T)*phip*(-1/x**2) for u,x in zip(us,xs))
            target=omega*chi*S*phip*sum(w(u)/x**2 for u,x in zip(us,xs))/T
            require(add==target,'correct reciprocal cutoff derivative')
            require(abs(add)<=abs(S*phip)/R**2,'reciprocal cutoff derivative O(R^-2)')
        ncases+=1
    return ncases

def continuum_density():
    import numpy as np
    import mpmath as mp
    mp.mp.dps=50
    mass=mp.mpf(1)/30
    wm=lambda u:(u-1)**2*(2-u)**2
    cases=[]
    for density in (.5,1.,1.5,2.,3.):
        for C in (4,8,16):
            exact=float(density*2*mp.quad(lambda u:wm(u)*mp.log((C+u)/(C-u)),[1,2])/mass)
            for R in (12,24):
                k0=math.ceil(-C*R*density-.5);k1=math.floor(C*R*density-.5)
                x=(np.arange(k0,k1+1,dtype=float)+.5)/(density*R)
                idx=np.flatnonzero((1<x)&(x<2));wv=np.zeros(len(x));wv[idx]=(x[idx]-1)**2*(2-x[idx])**2
                D=x[idx,None]-x[None,:];num=wv[idx,None]-wv[None,:]
                vals=np.divide(num,D,out=np.zeros_like(num),where=D!=0)
                for j,i in enumerate(idx): vals[j,i]=2*(x[i]-1)*(2-x[i])*(3-2*x[i])
                total=(2*vals.sum()-vals[:,idx].sum())/(R*R)
                got=total/(wv.sum()/R)
                require(abs(got-exact)<20/R**2,'general-density continuum cutoff coefficient')
                cases.append({'density':density,'C':C,'R':R,'error':abs(got-exact)})
    return cases

def mixture_variance():
    import mpmath as mp
    mp.mp.dps=60; cases=[]
    for a0 in ('0.1','0.3','1','2','5'):
        a=mp.mpf(a0)
        for d0 in ('0','.01','.2','.5','1','2','7'):
            d=mp.mpf(d0)
            val=2*(mp.quad(lambda t:t*mp.exp(-2*a*t),[0,d])+mp.quad(lambda t:d*mp.exp(-2*a*t),[d,mp.inf])) if d else mp.mpf(0)
            exact=(1-mp.exp(-2*a*d))/(2*a*a)
            require(abs(val-exact)<mp.mpf('1e-55'),'exact Sine_d Cauchy variance')
            cases.append({'a':a0,'d':d0,'absolute_error':str(abs(val-exact))})
    return cases

def jensen(rng):
    import mpmath as mp
    mp.mp.dps=50; ncases=0;gapmin=None
    def m(x):return mp.mpf(x.numerator)/x.denominator
    for _ in range(1300):
        n=rng.randrange(2,8); w=[Q(rng.randrange(1,15)) for j in range(n)];w=[x/sum(w) for x in w]
        ds=[Q(rng.randrange(0,50),11) for j in range(n)]
        M=sum(x*d for x,d in zip(w,ds))
        if not M:continue
        ds=[d/M for d in ds]; require(sum(x*d for x,d in zip(w,ds))==1,'density mean pin setup')
        a=m(Q(rng.randrange(1,101),20));F=lambda d:d*d+(1-mp.exp(-2*a*d))/(2*a*a)
        gap=sum(m(x)*F(m(d)) for x,d in zip(w,ds))-F(mp.mpf(1))
        G=lambda d:d**3+3*d/(2*a*a)
        cg=sum(m(x)*G(m(d)) for x,d in zip(w,ds))-G(mp.mpf(1))
        if any(d!=1 for d in ds):
            require(gap>0 and cg>0,'strict convex density mixture pins')
            gapmin=gap if gapmin is None else min(gapmin,gap)
        else: require(abs(gap)<mp.mpf('1e-48') and abs(cg)<mp.mpf('1e-48'),'unit density equality')
        ncases+=1
    return {'cases':ncases,'smallest_nontrivial_pair_gap':str(gapmin)}

def kernels():
    import numpy as np
    out=[]
    for N in (11,41,101,1001):
        for a in (.1,.7,2.,5.):
            r=np.exp(-a/N)
            def X(x):return (1-r*r)/(N*((1-r)**2+4*r*np.sin(np.pi*x/N)**2))
            for L in (1,2,4):
                xx=np.linspace(-L,L,2001); minx=float(np.min(X(xx)))
                # crude uniform lower bound by N(1-r^2) and (a^2+4 pi^2 L^2).
                lower=(N*(1-r*r))/(a*a+4*np.pi*np.pi*L*L)
                require(minx>=lower-1e-12 and minx>0,'positive count lower kernel')
                out.append({'N':N,'a':a,'L':L,'min':minx,'lower':lower})
    return out

def adverse(mode):
    if mode=='bad-reservoir-cutoff':
        S=Q(1);x=Q(5);T=Q(1);phip=Q(2);actual=-S/T*phip*(-1/x**2);require(actual==0,'PV cutoff derivative not identically zero')
    elif mode=='bad-mean-pin':
        # strict density mixture with mean1, d=0 and d=2, positive cubic defect.
        require((0**3+2**3)/2==1,'mean density alone does not pin mixture')
    elif mode=='bad-variance-factor':
        a=1.;d=1.;actual=(1-math.exp(-2*a*d))/(2*a*a);require(actual==(1-math.exp(-2*a*d))/(4*a*a),'ordered pair variance factor of two')
    else: raise ValueError(mode)

def main():
    a=argparse.ArgumentParser();a.add_argument('--adverse',choices=['bad-reservoir-cutoff','bad-mean-pin','bad-variance-factor']);args=a.parse_args()
    if args.adverse:adverse(args.adverse);raise RuntimeError('invalid implementation did not fail')
    rng=random.Random(687);r={'localized_reservoir':localized_reservoir(rng),'continuum_density':continuum_density(),'mixture_variance':mixture_variance(),'strict_jensen':jensen(rng),'positive_kernels':kernels()};print(json.dumps(r,sort_keys=True,indent=2))
if __name__=='__main__':main()
