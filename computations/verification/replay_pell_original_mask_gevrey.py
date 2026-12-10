#!/usr/bin/env python3
"""Rigorous original mask moment by flat-endpoint trapezoid convolution
and rational outer Newton--Cotes. No floating predicate or scipy/MPFR.
"""
from fractions import Fraction as Q
from math import factorial,isqrt,lcm
from decimal import Decimal,localcontext
from pathlib import Path
import hashlib,json
def need(o):
    if not o:raise ArithmeticError("mask enclosure failed")
def ceilp(a,b):return -((-a)//b)
def atan(v,n):
    s=sum((Q((-1)**k,(2*k+1)*v**(2*k+1)) for k in range(n)),Q(0))
    t=Q((-1)**n,(2*n+1)*v**(2*n+1))
    return min(s,s+t),max(s,s+t)
def weights(n):
    w=[]
    for j in range(n+1):
        p=[Q(1)]
        for k in range(n+1):
            if k==j:continue
            pp=[Q(0)]*(len(p)+1)
            for i,z in enumerate(p):
                pp[i]+=Q(-k,j-k)*z;pp[i+1]+=Q(n,j-k)*z
            p=pp
        w.append(sum(z/(i+1) for i,z in enumerate(p)))
    need(all(sum(a*(Q(j,n)**k) for j,a in enumerate(w))==Q(1,k+1) for k in range(n+1)))
    return w
def main():
    L=65536;n=16;S0=10**33;S=10**48
    need(Q(27,10)**100>10**40)
    def val(j):
        if not j:return 0
        den=j*(2*L-j);num=L*L
        if num>=100*den:return 0
        den*=128
        # Alternating e^(-num/den), upper with even 42, lower with odd 43.
        lo=hi=sl=sh=S
        for k in range(1,44):
            lo=lo*num//(den*k);hi=ceilp(hi*num,den*k)
            if k%2:sl,sh=sl-hi,sh-lo
            else:sl,sh=sl+lo,sh+hi
            if k==42:up=sh
        low=sl
        need(0<=low<=up<=S)
        for k in range(7):
            low=low**2//S;up=ceilp(up**2,S)
        v=low*S0//S
        need(0<=v<=S0 and up*S0<=(v+2)*S)
        return v
    A=[val(j) for j in range(L+1)]
    # Coefficients of an exact integer square, no radix carries.
    b=32;need((L+1)*S0**2<1<<(8*b))
    packed=int.from_bytes(b''.join(v.to_bytes(b,'little') for v in A),'little')
    packed=(packed*packed).to_bytes((2*L+1)*b,'little')
    conv=[int.from_bytes(packed[b*j:b*(j+1)],'little') for j in range(L+1)]
    for j in (0,1,77,1199,3071,L//2,L-1,L):
        need(conv[j]==sum(A[i]*A[j-i] for i in range(j+1)))
    w=weights(n);den=lcm(*(q.denominator for q in w));wi=[int(q*den) for q in w]
    es=Q(12)*Q(3,L)**24*factorial(24)**2+Q(4,S0)
    # |p(actual)-p_hat| <= es; both nonnegative and <=1, hence
    # errors p^2 and (2-u)p^2 bounded by 4es.
    err=7*Q(18*n,L)**(n+1)*factorial(n+1)+4*es*sum(map(abs,w))
    a0=a1=0
    for s in range(0,L,n):
        for j,t in enumerate(wi):
            i=s+j; z=t*conv[i]*conv[i]
            a0+=z;a1+=z*(2*L-i)
    # p_hat = conv/(L*S0^2), composite-rule panel width n/L.
    d=L**3*S0**4*den
    R0=Q(n*a0,d);R1=Q(n*a1,d*L)
    need(R0>err)
    Imin=(R1-err)/(R0+err);Imax=(R1+err)/(R0-err)
    a,A=atan(5,35);b,B=atan(239,13)
    pi0=16*a-4*B;pi1=16*A-4*b
    rt=isqrt(2*10**90);sq0=Q(rt,10**45);sq1=Q(rt+1,10**45)
    kc=Q(29967903,4000000)
    zmin=2*kc*pi0*pi0*sq0*Imin;zmax=2*kc*pi1*pi1*sq1*Imax
    def grid(x0,x1,n):
        D=10**n;low=x0.numerator*D//x0.denominator
        high=ceilp(x1.numerator*D,x1.denominator)
        return [f'{v//D}.{v%D:0{n}}' for v in (low,high)]
    need(zmax-zmin<Q(1,10**16))
    return dict(mesh=L,positive_bump_scale=str(S0),inner_EM_order=24,outer_interpolant_degree=n,
                quadrature_abs_error=grid(0*err,err,28),
                mask_moment_interval=grid(Imin,Imax,20),
                scaled_response_coefficient_interval=grid(zmin,zmax,18),
                r83_physical_interval_with_rational_guards=grid(zmin-Q(8,10**15),zmax+Q(8,10**15),16),
                self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=='__main__':print(json.dumps(main(),sort_keys=True))
