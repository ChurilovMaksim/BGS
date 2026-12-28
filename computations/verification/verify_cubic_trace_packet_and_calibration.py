#!/usr/bin/env python3
"""Independent realizations of the exact Chebyshev expansion and the finite two-parameter tuning.
No true native eigenvalues in this comparator verifier. All checks active under -O/-OO."""
from fractions import Fraction as F
from collections import Counter
import json, math
import numpy as np
from scipy.optimize import brentq
count=Counter(); Z=(F(0),F(0)); I=(F(1),F(0))
def need(b,k):
    if not b: raise ArithmeticError(k)
    count[k]+=1
def add(a,b):return a[0]+b[0],a[1]+b[1]
def mul(a,b):return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def sc(t,a):return t*a[0],t*a[1]
def sq(a):return a[0]**2+a[1]**2
def plus(P,Q,t=1):
    S=P.copy()
    for k,b in Q.items():S[k]=add(S.get(k,Z),sc(t,b))
    return {k:v for k,v in S.items() if v!=Z}
def prod(P,Q):
    S={}
    for k,a in P.items():
        for j,b in Q.items():S[k+j]=add(S.get(k+j,Z),mul(a,b))
    return {k:v for k,v in S.items() if v!=Z}
def tr(N,H):
    # q = twice-frequency. Q may cross other Chebyshev packets; we add them before comparing.
    e=max(map(abs,H)); end=4*N+3
    c={N:I,**{(N-q)//2:sc(2,a) for q,a in H.items()}}
    p=[Z]*(end+1)
    for m in range(1,end+1):
        a=sc(m,c.get(m,Z))
        for j,z in c.items():
            if j<m:a=add(a,mul(z,p[m-j]))
        p[m]=sc(-1,a)
    A={0:I};B={q:sc(-1,v) for q,v in H.items()};tot=[Z]*(end+1);nh=[0]*(end+1)
    k=1
    while k*(N-e)<=2*end:
        for q,b in B.items():
            need((k*N-q)%2==0,'half_mode_parity')
            m=(k*N-q)//2
            if 0<m<=end:
                tot[m]=add(tot[m],sc(F(2*m,k),b));nh[m]+=1
        A,B=B,plus({q:sc(-2,v) for q,v in prod(H,B).items()},A,-1);k+=1
    for m in range(1,end+1):
        need(tot[m]==p[m],'all_clock_gaussian_rational_Newton_vs_Chebyshev')
        if nh[m]>1:need(tot[m]==p[m],'overlapping_packets_not_assumed_disjoint')
        if 2*m<N-e:need(p[m]==Z,'long_exact_prefix')
    if N>8*e:
        cube=plus({q:sc(3,v) for q,v in H.items()},prod(H,prod(H,H)),-4); E=F(0)
        for m in range(1,end+1):
            if 5*N<=4*m<=7*N:
                q=3*N-2*m;need(p[m]==sc(F(2*m,3),cube.get(q,Z)),'individual_raw_complex_band_trace')
                E+=16*(1-F(2*abs(q),N))**2*sq(p[m])/N**2
        Q=sum(16*(1-F(2*abs(q),N))**2*(1+F(q*q,9*N*N))*sq(z) for q,z in cube.items())
        need(Q==E,'exact_sampled_tent')
    return p
def H(q):
    ans={}
    for j in q:
        a=(F(j%3-1,31),F((j%5)+1,37));ans[j]=a;ans[-j]=a[0],-a[1]
    require=sum(abs(float(x))+abs(float(y)) for x,y in ans.values())
    need(require<1,'strict_envelope')
    return ans
for n,q in [(13,[1,3]),(17,[1,3]),(31,[1,3]),(41,[1,3]),(63,[1,3,5]),(83,[1,3,5]),(101,[1,3,5])]:
    tr(n,H(q))
# Direct circle roots independently realize nonreal power data -- not just their squared norms.
for n in (131,257):
    hh=H([1,3,5]);j=np.arange(n);sgn=(-1.)**j
    def wave(s):return sum(complex(*v)*np.exp(np.pi*1j*q*s) for q,v in hh.items()).real
    x=j+.5
    for _ in range(23):x=j+.5+sgn*np.arcsin(wave(x/n))/np.pi
    need(np.max(np.abs(np.cos(np.pi*x)+wave(x/n)))<2e-13,'true_polynomial_roots')
    c=plus({q:sc(3,v) for q,v in hh.items()},prod(hh,prod(hh,hh)),-4)
    for m in range((5*n+3)//4,7*n//4+1):
        z=complex(*sc(F(2*m,3),c.get(3*n-2*m,Z)))
        need(abs(np.exp((2j*np.pi*m/n)*x).sum()-z)<3e-10,'unit_circle_direct_unnormalized_complex')
# Actual finite calibration: anti-Fourier truncation, attenuation, then cubic, not vice versa.
M=16384; s=np.arange(M)/M; f=np.fft.fftfreq(M,1/M)+.5
z=np.exp(2j*np.pi*s); base=np.exp(np.pi*1j*s); omega=np.exp(2j*np.pi/3);r0=(2/3)**(1/3)
def pr(n,i,r):
    D=int(math.log(n)**2)+.5; ea=np.exp(-.052*D)
    W=base*np.exp(.5*(np.log(1+r/z)-np.log(1+r*z)));H0=[W.imag,(omega*W).imag][i]
    F0=np.fft.fft(H0/base)/M; keep=np.abs(f)<=D
    hh=np.real(base*np.fft.ifft(M*F0*keep)*(1-ea))
    ac=(3*hh-4*hh**3);fc=np.fft.fft(ac/base)/M
    target=16*np.sum((1-4*np.abs(f)/n)**2*(1+4*f*f/(9*n*n))*np.abs(fc)**2)
    return target,fc,hh
data=[]
for n in (41**3,41**4,41**5,41**6,41**7):
    D=int(math.log(n)**2)+.5; RR=[]; CC=[]
    for i in [0,1]:
        r=brentq(lambda y:pr(n,i,y)[0]-8/3, .81,.911,xtol=1e-14)
        val,fc,h=pr(n,i,r); RR.append(r);CC.append(fc)
        need(abs(val-8/3)<1.2e-12,'independently_calibrated_finite_tent')
        need((pr(n,i,r+.00001)[0]-pr(n,i,r-.00001)[0])/.00002<-10,'nonzero_finite_parameter_derivative')
        need(np.max(abs(h))<1+2e-15,'sampled_envelope_after_strict_analytic_guard')
    tol=100*np.exp(-.052*D)+1e-12
    need(abs(RR[0]-RR[1])<tol and max(abs(CC[0]-CC[1]))<tol,'two_parameters_and_entire_signed_cubic_close')
    data.append((n,float(D),*map(float,RR),float(max(abs(CC[0]-CC[1])))))
for r in [.81,r0,.91]:
    W=base*np.exp(.5*(np.log(1+r/z)-np.log(1+r*z)))
    h1=W.imag;h2=(omega*W).imag;hb=(np.exp(.61j)*W).imag
    cc=lambda h:3*h-4*h**3
    need(max(abs(cc(h1)-cc(h2)))<48*np.finfo(float).eps+12*max(abs(abs(W)-1)),'signed_cubic_identity')
    need(max(abs(cc(h1)-cc(hb)))>.4,'non_cube_twist_negative_control')
    need(abs(np.mean(h2*h2-h1*h1)-3*r/4)<2e-14,'different_Palm_gap_readouts')
    need(abs(16*np.mean(cc(h1)**2)-8*(1-r**3))<1e-12,'continuum_calibration')
print(json.dumps(dict(checks=dict(sorted(count.items())),calibrations=data,scope='nonnative deterministic comparators; numerical finite tuning checked to arithmetic precision, exact level is analytic'),sort_keys=True))
