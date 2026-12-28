#!/usr/bin/env python3
"""Independent product-Gibbs relative-block, convolution emission and true tilted moment controls."""
if not __debug__:raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from fractions import Fraction as F
from itertools import product
import math
import cmath
import numpy as np
def ck(t,m):
    if not t:raise ArithmeticError(m)
def markov():
    P=((F(4,5),F(1,5)),(F(7,20),F(13,20)));pi=(F(7,11),F(4,11));ev=F(9,20)
    def rate(a,b,g):return pi[b]+ev**g*((a==b)-pi[b])
    def law(w):
        p=pi[w[0]]
        for x,y in zip(w,w[1:]):p*=P[x][y]
        return p
    ct=0
    for h in (1,2,3):
        W=list(product((0,1),repeat=h))
        for g in (0,1,3,7):
            joint={(a,b):law(a)*rate(a[-1],b[0],g+1)*law(b)/pi[b[0]] for a in W for b in W}
            ck(sum(joint.values())==1,'stationary dependent blocks total probability')
            for (a,b),v in joint.items():
                ck(v <= (1+2*ev**g)*law(a)*law(b),'relative bound including rare cylinder probabilities');ct+=1
            if h<3:
                for r in (1,2,3):
                    # Chosen correlated event across all copies/columns, expressly not a rectangle of two-column events.
                    # Equality of total block parity on the two dates.
                    den=sum(joint[a,b] for a in W for b in W if (sum(a)+sum(b))%2==0)
                    ref=sum(law(a)*law(b) for a in W for b in W if (sum(a)+sum(b))%2==0)
                    corr=(1+(2*den-1)**r)/2;prodref=(1+(2*ref-1)**r)/2
                    ck(corr<=(1+2*ev**g)**r*prodref,'relative transfer for nonlinear product-clock-table event');ct+=1
    return ct
def ladder():
    rng=np.random.default_rng(411631);ct=0
    for n in (5,8,11,15):
        xi=np.arange(n);rho=rng.uniform(.25,1.3,n);rho/=rho.sum()
        f=rng.uniform(.5,1,n)*np.exp(2j*np.pi*rng.uniform(size=n));y=np.fft.fft(rho*f)
        v=np.fft.fft(rho);u=np.abs(y)**2;M=lambda s:np.mean(u**s)
        for r in range(1,10):
            # Direct r-fold convolutions of true complex |f|≤1 emission vs ordinary probability.
            law=np.zeros(n);law[0]=1;emit=law.astype(complex)
            for _ in range(r):
                law=sum(rho[j]*np.roll(law,j) for j in xi);emit=sum((rho*f)[j]*np.roll(emit,j) for j in xi)
            ck(max(np.abs(emit)-law)<2e-13 and np.max(np.abs(np.fft.fft(emit)-y**r))<1e-12,'same true scalar powers via pushforward, not independent quantum spectra');ct+=1
            ck(np.max(np.abs(np.fft.fft(law)-v**r))<1e-12,'convolution large Fourier differences and root threshold');ct+=1
            for z in (.17,.33,.51):
                Ef=u>=z*z
                for s in (r-.7,r-.3,r):
                    if s<=0:continue
                    tilt=np.mean(u**s*Ef)/M(s); ref=np.mean(u**r*Ef)/M(r)
                    ck(tilt<=ref+1e-14 and M(s+1)/M(s)<=M(r+1)/M(r)+1e-14,'real-order rounding monotonic; normalized moments, not absolute moments');ct+=1
                    ck(tilt<=np.mean(Ef)/M(s)+1e-14,'retained unweighted tail over actual numerator');ct+=1
                    ck(M(s+1)/M(s)<=z*z+tilt+1e-14,'split at |y| threshold, do not forget its square');ct+=1
    # Counterexample to a conversion of compatible moments into a prescribed-twist upper bound.
    t=np.zeros(20001);t[0]=1;ck(t.max()==1 and np.mean(t**8)<5e-5,'small averaged tail leaves a distinguished outlier')
    return ct
if __name__=='__main__':print('PASS: exact product-Gibbs relative-block table checks',markov(),'; complex convolution emission, high-tilt and adjacent real-order controls',ladder(),'; expected failure of single-twist transfer')
