#!/usr/bin/env python3
"""Optional actual native N=41 replay for the count and lattice side of TRACE-1879.
No synthetic trace data; computes the literal kick with 112 decimal digits.
Does not directly compute the W6 monodromies or certify asymptotic constants.
Requires mpmath. Without bytecode writes: python3 -B verify_physical_lattice41.py
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import cmath
import math
import mpmath as mp
from verify_actual_w6_factorial_lattice import A as coeff, smooth_indicator, indicator

def main():
    mp.mp.dps=112
    N=41; tau=mp.mpf("1e-80"); U0=mp.matrix(N); A=mp.zeros(N)
    roots=[mp.expjpi(mp.mpf(2*j)/N) for j in range(N)]
    for x in range(N):
        for y in range(N):
            U0[x,y]=roots[(-pow(8,-1,N)*(3*x*x-2*x*y+3*y*y))%N]/mp.sqrt(N)
    def r(q):
        return (1-mp.cospi(14*q))*(1+mp.cospi(2*q))
    for x in range(N):
        q=mp.mpf(x)/N
        A[x,x]=mp.cospi(14*q)+r(q)*(mp.mpf(".1")+mp.sinpi(2*q)/100)-mp.mpf(".1")
        w=mp.mpc(-3,-4)*r(q+mp.mpf(".5")+mp.mpf(1)/(2*N))/1000
        A[x,(x+1)%N]+=w
        A[(x+1)%N,x]+=mp.conj(w)
    U=mp.expm(1j*tau*N*A)*U0
    kick=max(abs(z) for z in U-U0)
    unit=max(abs(z) for z in U.H*U-mp.eye(N))
    assert mp.mpf("1e-81")<kick<mp.mpf("1e-77") and unit<mp.mpf("1e-105")
    # eig, unlike a bare-map approximation, retains the actual tiny splitting.
    eig=mp.eig(U,left=False,right=False)
    radial=max(abs(abs(z)-1) for z in eig)
    assert radial<mp.mpf("1e-95"),radial
    trace_errors=[]
    for m in (1,2,4,5,8):
        power=U**m
        err=abs(mp.fsum(z**m for z in eig)-mp.fsum(power[i,i] for i in range(N)))
        trace_errors.append(err)
    assert max(trace_errors)<mp.mpf("1e-95")
    print("N=41, pin=1e-80, decimal precision=112; max kick entry, unitarity, radial/traces:",
          *(mp.nstr(x,10) for x in (kick,unit,radial,max(trace_errors))))
    unfolded=[float(mp.arg(z)*N/(2*mp.pi))%N for z in eig]
    # The following macroscopic quadrature does not purport to resolve 1e-80
    # phase splittings in double precision; construction/trace checks above do.
    I=(-.19,.47); L=I[1]-I[0]; a=.9; M=1650
    e2pi=lambda y: cmath.exp(2j*math.pi*y)
    p=[sum(e2pi(m*y/N) for y in unfolded) for m in range(1,M+1)]
    f=[coeff(N,a,I,m)*z for m,z in enumerate(p,1)]
    fourier=max(abs((L+2*sum(w*e2pi(-m*x/N) for m,w in enumerate(f,1)).real)
                    -sum(smooth_indicator(y-x,I,N,a) for y in unfolded))
                for x in (-7.12,-.371,.229,3.54,16.09))
    assert fourier<1e-10,fourier
    print("CDF vs physical Fourier smoothing max discrepancy:",f"{fourier:.4g}")
    grid=6400
    for a in (.06,.015,.003):
        err={k:0. for k in (1,8,64)}
        for j in range(grid):
            x=N*(j+.371)/grid
            sharp=sum(indicator(y-x,I,N) for y in unfolded)
            c=sum(smooth_indicator(y-x,I,N,a) for y in unfolded)
            for k in err:
                u=2*math.pi*k
                assert abs(cmath.exp(1j*u*sharp)-1)<1e-10
                err[k]+=abs(cmath.exp(1j*u*c)-1)/grid
        vals=[err[k]/(a*(2*math.pi*k)**(1/3)) for k in err]
        assert max(vals)<3.2
        print(f"a={a:g}, common-origin quadrature cubic-tail ratios at k=(1,8,64):",*(f"{v:.6f}" for v in vals))
    print("PASS: actual tower N=41 count side; no asymptotic empirical conclusion")
if __name__=="__main__":
    main()
