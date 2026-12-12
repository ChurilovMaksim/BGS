"""Independent finite guards for the exponentially alternating cap/completion classes.

Exact Gaussian integer, rational and combinatorial checks; high-precision
synthetic nonconstant area models and asymptotic scale checks only.
These are not physical orbit samples or certified quadratures.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from fractions import Fraction as F
from collections import Counter
from math import comb, factorial
from mpmath import mp

stats = Counter()


def mul(x,y):
    a,b = x
    c,d = y
    return (a*c-b*d,a*d+b*c)


def powers(z,n):
    p=[(1,0)]
    for _ in range(n):
        p.append(mul(p[-1],z))
    return p


# Gaussian-integer common cap and completed local rows. The completion
# is small, not exactly zero, to detect inaccurate direct cancellation.

def main():
    B=10**7
    cap=(B,1)
    done=(1,2)
    edge=(done[0]-cap[0],done[1]-cap[1])
    for s in range(2,17,2):
        C,E,D=[powers(z,s) for z in (cap,edge,done)]
        total=[0,0]
        for mask in range(2**s):
            k=mask.bit_count()
            value=mul(C[s-k],E[k])
            assert (-1)**k*value[0]>0
            assert abs(value[0]-(-1)**k*B**s)+abs(value[1]) <= 4*s*B**(s-1)
            total[0]+=value[0]
            total[1]+=value[1]
            stats["signed Boolean patterns"] += 1
        assert tuple(total)==D[s]
        assert abs(total[0]-C[s][0])>B**s//2
        assert abs(total[0]-E[s][0])>B**s//2
        stats["exact completion products"]+=1
        for L in (2,3,7):
            m=5*s*L+1
            n=2*s
            raw=m*m*factorial(n)*comb(m-n*L+n-1,n-1)//(2**s*factorial(s+1))
            packing=F(1)
            for j in range(1,n):
                packing *= F(m-n*L+j,m)
            assert F(raw,n)==m*packing*F(m*m,2)**s/factorial(s+1)
            assert F(1,2**(n-1)) <= packing <= 1
            stats["rooted packing identities"] += 1

    assert F(7,16)*F(9,5)==F(63,80)
    assert F(63,80)-F(2,8)==F(43,80)>F(1,2)
    assert 1+F(1,8)-F(63,80)-F(1,2)==-F(13,80)
    assert 1-F(1,8)-F(1,2)==F(3,8)

    mp.dps=115
    for M in (1,2,3,5,13,64,256,1024,4096):
        HM=2*(mp.si(4*mp.pi*M)-mp.si(2*mp.pi*M))
        assert 0 < HM and mp.mpf("0.90") < 2*mp.pi*M*HM < mp.mpf("1.1")
        saw=sum((j+1)*mp.log1p(mp.mpf(1)/j)-1 for j in range(2*M,4*M))
        assert 0 < saw and abs(saw-mp.log(2)/2) < mp.mpf(1)/(6*M)
        # Exact flat completed integral is zero at each t; positive mass is not.
        assert 0 < saw/(2*M) < mp.mpf(1)/M
        stats["flat signed and absolute checks"] += 1

    # Test conservative packing envelopes without evaluating a huge factorial.
    bounds=[]
    for k in (8,16,32,40,48,64):
        M=2**k+1
        N=M**8
        h=1/(2*mp.pi*N)
        delta=mp.sqrt(M*h)
        HM=2*(mp.si(4*mp.pi*M)-mp.si(2*mp.pi*M))
        S=2*int(mp.floor(mp.sqrt(N/mp.log(N))/32))
        L=20*int(mp.ceil(S*mp.log(N)))
        assert N%2 and 2*S*L <= N/2 and S%2==0
        assert S*M*M*delta**mp.mpf("1.8") < 1
        logfac=mp.loggamma(S+2)
        lo=(mp.log(N)-(2*S-1)*mp.log(2)+S*mp.log(N*N*h*HM)-logfac)/(S*mp.log(N))
        hi=(mp.log(N)+S*mp.log(N*N*h*M*delta**mp.mpf("1.8"))-logfac)/(S*mp.log(N))
        assert lo>0 and hi<0
        bounds.append((lo,hi))
        stats["log-scale model envelopes"] += 1
    assert abs(bounds[-1][0]-mp.mpf(3)/8)<mp.mpf("0.02")
    assert abs(bounds[-1][1]+mp.mpf(13)/80)<mp.mpf("0.02")

    # Nonconstant normalized area chart rho=1+c*u*v, j=u*v+c*(u*v)^2/4.
    # The action width is exactly 2*kappa*M*t at t=|u|/Delta, despite the
    # nontrivial common endpoint shift; rational seam labels avoid floor drift.
    mp.dps=65
    x,w=mp.gauss_quadrature(27,"legendre")
    quad=list(zip(x,w))
    tol=mp.mpf("1e-39")
    maxdef=mp.mpf(0)
    nonzero=0
    for M in (3,5,7):
        N=M**8
        h=1/(2*mp.pi*N)
        delta=mp.sqrt(M*h)
        c=mp.mpf(1)/2
        eps0=F(1,10**20)
        for k in (2*M+1,3*M,4*M-1):
            for eta in (-eps0,F(0),eps0):
                turns=F(k)+eta
                K=-(-turns.numerator//turns.denominator)
                assert K==(k+int(eta>0))
                b=mp.pi*turns.numerator/turns.denominator
                l,r=-b+c*h*b**2/4,b+c*h*b**2/4
                end=l+2*mp.pi*K
                assert -tol <= end-r < 2*mp.pi

                def integral(left,right):
                    unit=mp.mpc(0)
                    val=mp.mpc(0)
                    mag=mp.mpf(0)
                    half=(right-left)/2
                    for X,W in quad:
                        z=left+half*(1+X)
                        q=2*z/(1+mp.sqrt(1+c*h*z))
                        assert abs(z-q-c*h*q*q/4)<tol
                        factor=mp.sqrt(1+c*h*q)/(1+c*h*q/2)
                        # Synthetic bounded imaginary phase correction; not physical data.
                        Q=mp.exp(mp.j*h*h*q)
                        unit+=W*mp.exp(-mp.j*z)
                        val+=W*mp.exp(-mp.j*z)*Q*factor
                        mag+=W*factor
                    return unit*half,val*half,mag*half

                out=[mp.mpc(0),mp.mpc(0),mp.mpf(0)]
                for j in range(K):
                    part=integral(l+2*mp.pi*j,l+2*mp.pi*(j+1))
                    for i in range(3):
                        out[i]+=part[i]
                    stats["nonconstant action turns"]+=1
                added=integral(r,end)
                maxdef=max(maxdef,abs(out[0]))
                assert abs(out[0])<tol
                assert abs(out[1]) < M*delta**mp.mpf("1.8")
                nonzero += int(abs(out[1])>tol)
                assert abs(added[0]-(mp.exp(-mp.j*r)-mp.exp(-mp.j*end))/mp.j)<tol
                if eta==0:
                    assert abs(added[1])+abs(added[2])<tol
                else:
                    assert added[2]>0
                    assert (added[2]>mp.pi)==(eta>0)
                stats["ceiling seam cases"] += 1
    assert nonzero==stats["ceiling seam cases"]
    print(dict(stats))
    print("nonzero density-corrected completions",nonzero)
    print("max bare quadrature defect",mp.nstr(maxdef,10))
    print("last envelope slopes",*[mp.nstr(z,10) for z in bounds[-1]])


if __name__ == '__main__':
    main()
