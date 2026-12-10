#!/usr/bin/env python3
"""Independent exact Fourier and bidisk-constant checks for the normalized
imaginary-quadrature variance. No floating point required."""
import hashlib
import json
from fractions import Fraction as Q
from pathlib import Path


def need(x,message):
    if not x:
        raise ArithmeticError(message)


def coeff(k,l):
    # Gaussian integer coordinates of 4000*c_(k,l), ORDINARY MIDPOINT.
    def r(a):
        return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(a),0)
    if l==0:
        return ((2000 if abs(k)==7 else 0)+100*r(k)-(400 if k==0 else 0),5*(r(k+1)-r(k-1)))
    if abs(l)==1:
        t=(-1 if k%2 else 1)*r(k)
        return (-3*t,-4*l*t)
    return (0,0)


def atan_bounds(x,n):
    v=sum(((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n)),Q(0))
    w=v+(-1)**n*x**(2*n+1)/(2*n+1)
    return min(v,w),max(v,w)


def fixed(q,d,up=False):
    a=q.numerator*10**d
    i=-((-a)//q.denominator) if up else a//q.denominator
    return f'{i//10**d}.{i%10**d:0{d}d}'


def main():
    c={(k,l):coeff(k,l) for k in range(-9,10) for l in (-1,0,1) if coeff(k,l)!=(0,0)}
    T=lambda n:(3*n[0]+2*n[1],4*n[0]+3*n[1])
    inter=[(n,T(n)) for n in c if T(n) in c]
    need(len(c)==32 and inter==[((-1,1),(-1,-1)),((1,-1),(1,1))],'native support')
    need(all(k-l==0 for _,(k,l) in inter),'lag-one contraction exactly zero')
    total=sum((k-l)**2*(re**2+im**2) for (k,l),(re,im) in c.items())
    v=Q(total,4000**2)
    need(total==319658700 and v==Q(3196587,160000),'closed variance coefficient')
    # sqrt(2), lambda and projection separation; zero excluded from support.
    s0,s1=Q(1414,1000),Q(1415,1000);need(s0*s0<2<s1*s1,'sqrt(2)')
    la,lb=3+2*s0,3+2*s1
    need(19+10*s1<la**2,'no native return at lag >=2')
    need(lb<Q(8,5)**4 and la**3>Q(10,3)**4,'lambda^alpha and lambda^(-3/4)')
    need(20<3**4 and 3*10**6*Q(1+Q(8,5),1-Q(3,10))<2*10**7,'source norm')
    R,S=Q(1,10**19),Q(1,10**14)
    tmax=2*R;zmax=2*S
    need(6*2*10**6*tmax<Q(1,10000) and 12*10**10*tmax<1,'conjugacy Picard bounds')
    need(2*Q(1400,Q(1,1000))*(1+Q(1,10000))+1400<3*10**6,'flow composition Cauchy')
    need(Q(2*10**7,1-2*10**7*tmax)<3*10**7,'Banach sine majorant')
    K=10**11*tmax+10**8*zmax
    wmax=Q(3,10000)
    need(100*K<wmax,'one-sided perturbation')
    # exp(w)-1 <= w/(1-w); -log(1-epsilon) <= epsilon/(1-epsilon).
    need(9*wmax/(1-wmax)<Q(1,80),'isolated spectrum perturbation')
    need(Q(1,Q(5,100))+Q(8,Q(95,100)-Q(81,100))<80,'resolvent')
    need(Q(5,100)/(1-Q(5,100))<Q(6,100),'pressure logarithm')
    need(5/lb>Q(8,10) and 4/(lb*(lb-5))>Q(8,10),'backward-chain meeting')
    need(1+1/(Q(81,100)-Q(2,10))<4,'oscillation after coupling')
    tau=Q(1,10**80)
    B=2*Q(6,100)/S**2;x=tau/R
    err=B*x/(1-x);err2=2*B*x*x/(1-x)
    need(err<Q(13,10**35) and err2<Q(25,10**96),'literal remainder bounds')
    a,b=atan_bounds(Q(1,5),48);d,e=atan_bounds(Q(1,239),20)
    pi0,pi1=16*a-4*e,16*b-4*d
    ref=(v*pi0*pi0,v*pi1*pi1)
    lit=(ref[0]-err,ref[1]+err)
    out=dict(status='PASS',native_support=len(c),raw_diagonal_integer=total,
             nonzero_force_lags=[],annihilated_native_intersections=inter,
             variance_over_pi_squared=str(v),pi_machin_terms=[48,20],
             zero_coupling_outward=[fixed(ref[0],36),fixed(ref[1],36,True)],
             literal_sine_variance_outward=[fixed(lit[0],34),fixed(lit[1],34,True)],
             spectral_disk_R=str(R),source_disk_S=str(S),transfer_perturbation_norm_lt='1/80',
             absolute_literal_error_lt='1.3e-34',same_coupling_smooth_variance_error_lt='2.5e-95',
             non_claim='Analytic structural-conjugacy, coding, Gibbs and quantum comparison inputs are not proved by this replay.',
             self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__=='__main__':main()
