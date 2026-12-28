#!/usr/bin/env python3
"""Finite raw-carrier, exact offset/phase algebra, mixed-source and
bare-aperture checks for the broad difference escape theorem.
Not a proof of quantitative leakage or a literal BGS estimate."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from math import gcd
import json
import numpy as np


def t(a,n):
    x,y=a
    return ((3*x+2*y)%n,(4*x+3*y)%n)


def orbit(a,n,k):
    vals=[]
    for _ in range(k):
        vals.append(a);a=t(a,n)
    return vals,a


def det(a,b):
    return a[0]*b[1]-a[1]*b[0]


def exact_carrier():
    R={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
    coeff={}
    for k in range(-9,10):
        u=2000*(abs(k)==7)+100*R.get(k,0)-400*(k==0)
        v=5*(R.get(k+1,0)-R.get(k-1,0))
        if (u,v)!=(0,0):coeff[k,0]=(u,v)
        for l in (-1,1):
            if k in R:coeff[k,l]=(-3*R[k],-4*l*R[k])
    assert len(coeff)==32 and coeff[0,1]==(-12,-16)
    assert coeff[0,-1]==(-12,16)
    qnorm=lambda a: a[1]**2-2*a[0]**2
    assert {a for a in coeff if qnorm(a)%41==1}=={(0,1),(0,-1)}
    b=(0,1)
    O,final=orbit(b,41,5)
    assert len(set(O))==5 and final==b and (0,40) not in O
    assert gcd(det(b,t(b,41)),41)==1
    assert {a for a in coeff if (a[0]%41,a[1]%41) in O}=={b}
    # Exact powering verifies primitive period, including high tower
    # levels without constructing the enormous orbit.
    def matmul(a,b,n):
        return tuple(sum(a[2*i+k]*b[2*k+j] for k in (0,1))%n
                     for i in (0,1) for j in (0,1))
    def powmat(k,n):
        a=(3,2,4,3);v=(1,0,0,1)
        while k:
            if k&1:v=matmul(v,a,n)
            a=matmul(a,a,n);k//=2
        return v
    for level in range(1,21):
        n=41**level;period=5*41**(level-1)
        assert powmat(period,n)==(1,0,0,1)
        assert powmat(period//5,n)[1::2]!=(0,1)
        if level>1:assert powmat(period//41,n)[1::2]!=(0,1)
        assert gcd(det(b,t(b,n)),n)==1
    # Fully exact certificate that no signed unit power of the phase
    # ratio exists. xi_num=-7+24i maps to 1 under i->2 mod5, while
    # its denominator 25 maps to 0. Also verify the actual coefficient
    # ratio algebra without computing enormous Gaussian powers.
    assert ((-3)*(-3)-(-4)*(-4),2*(-3)*(-4))==(-7,24)
    assert (-7+24*2)%5==1 and 25%5==0 and 2*2%5==4
    # For exact Gaussian products inspect both small powers and the
    # modular invariant at a large family of signed cycle lengths.
    x,y=1,0
    for j in range(1,2001):
        x,y=(-7*x-24*y,24*x-7*y)
        assert (x+2*y)%5==1
        assert y!=0 or x%5!=0
        assert (x,y) not in [(25**j,0),(-25**j,0)]
    return len(coeff),20


def centered(x,n):
    return (x+n//2)%n-n//2


def retained(a,R):
    x,y=map(abs,a)
    return x<=R and y*y<=2*(R-x)**2


def exits():
    cases=0;worst=0
    for n,R in [(1681,9),(1681,30),(68921,84)]:
        H=1
        while 5**H<=2*R*R:H+=1
        assert 8*8*2*R*R<n*n
        A=[(x,y) for x in range(-R,R+1) for y in range(-2*R,2*R+1)
           if (x or y) and retained((x,y),R)]
        for a in A:
            for sign in (-1,1):
                x,y=a
                for j in range(1,H+1):
                    nx,ny=3*x+sign*2*y,sign*4*x+3*y
                    b=(centered(nx,n),centered(ny,n))
                    if not retained(b,R):
                        worst=max(worst,j)
                        break
                    assert b==(nx,ny)
                    x,y=b
                else:raise AssertionError('no bare exit')
                cases+=1
    return cases,worst


def weyl(n,a):
    x=np.arange(n);v=pow(2,-1,n)
    b,d=a # modulation first, translation second
    W=np.zeros((n,n),complex)
    W[x,(x+d)%n]=np.exp(2j*np.pi*((b*(x+v*d))%n)/n)
    return W


def source_check():
    rng=np.random.default_rng(1282041)
    maxerr=0.;cases=0;c=(-3-4j)/1000
    for n in (5,9,15,41):
        b=(0,1);B=weyl(n,b);Bm=weyl(n,(0,n-1));vhalf=pow(2,-1,n)
        # Standard modulation-first convention omega(b,a)=b_y*a_x-
        # b_x*a_y. Verify directly by matrices, not assumed phase.
        for _ in range(32):
            a=tuple(int(x) for x in rng.integers(0,n,2))
            d=tuple(int(x) for x in rng.integers(0,n,2))
            beta=tuple((a[i]-d[i])%n for i in (0,1))
            plus=tuple((a[i]+b[i])%n for i in (0,1))
            target2=tuple((beta[i]+b[i])%n for i in (0,1))
            # The two incoming base-zero labels have the same possible
            # output pair. Obtain coefficients by independent matrix
            # commutators and HS coefficient extraction.
            X0=weyl(n,a);Y0=weyl(n,beta)
            X1=weyl(n,plus);Y1=weyl(n,target2)
            z=rng.normal()+1j*rng.normal()
            zp=rng.normal()+1j*rng.normal()
            second=np.trace(Y1.conj().T@(B@Y0-Y0@B))/n
            first=np.trace(X0.conj().T@(Bm@X1-X1@Bm))/n
            expected=2j*(c*z*np.sin(2*np.pi*(vhalf*det(beta,b)%n)/n)
                         -c.conjugate()*zp*np.sin(2*np.pi*(vhalf*det(a,b)%n)/n))
            err=abs(c*z*second+c.conjugate()*zp*first-expected)
            assert err<1.e-13;maxerr=max(maxerr,float(err));cases+=1
    return cases,maxerr


def mixed_stack():
    # Finite direct ranks on the base-zero coefficient fibre, including
    # adversarial nonzero offsets and a real-rail false certificate.
    counts=0;smallest=float("inf")
    for n in (5,9,15):
        b=(0,1);bp=t(b,n);v=pow(2,-1,n);c=-3-4j
        lab=list(product(range(n),repeat=2));idx={a:i for i,a in enumerate(lab)}
        N=n*n
        def rail(d,b,c):
            R=np.zeros((N,N),complex)
            for i,a in enumerate(lab):
                aft=((a[0]+b[0])%n,(a[1]+b[1])%n)
                beta=((a[0]-d[0])%n,(a[1]-d[1])%n)
                sb=2*np.sin(2*np.pi*(v*det(beta,b)%n)/n)
                sa=2*np.sin(2*np.pi*(v*det(a,b)%n)/n)
                R[i,i]=c*sb;R[i,idx[aft]]-=c.conjugate()*sa
            return R
        offsets=lab if n<15 else [(0,0),(0,1),(7,0),(3,9),(5,5)]
        for d in offsets:
            A=np.vstack([rail(d,b,c),rail(d,bp,c)])
            s=np.linalg.svd(A,compute_uv=False)
            nulls=int(np.count_nonzero(s<1.e-10))
            expected=int(d==(0,0))
            assert nulls==expected
            smallest=min(smallest,float(s[-1-expected]))
            if expected:
                assert np.linalg.norm(A[:,0])<1.e-13
            counts+=1
        # The real rail alternative has an extra exact zero direction:
        # constant diagonal coefficients satisfy both source recurrences.
        A=np.vstack([rail((0,0),b,1),rail((0,0),bp,1)])
        assert np.linalg.norm(A@np.ones(N))<1.e-12
        assert np.count_nonzero(np.linalg.svd(A,compute_uv=False)<1.e-10)>=2
    return counts,smallest


if __name__=='__main__':
    a,b=exact_carrier();c,d=exits();e,f=source_check();g,h=mixed_stack()
    print(json.dumps({'native_raw_modes':a,'exact_tower_levels':b,
      'bare_exit_control_cases':c,'max_exit_clock':d,
      'independent_source_matrix_cases':e,'source_error_max':f,
      'mixed_fiber_rank_cases':g,'smallest_tested_nonzero_singular':h,
      'phase_circulation_exact_powers':2000,
      'scope':'finite arithmetic and source controls, not leakage rate'},sort_keys=True))
