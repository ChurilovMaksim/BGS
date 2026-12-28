#!/usr/bin/env python3
"""Finite exact and numerical guards; no positive-coupling asymptotic estimate."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from random import Random
import cmath, math

def moments(labels,powers):
    n=len(labels)
    xs=sorted(labels)
    mean=F(n,2)-sum(xs)/n
    mids=[F(j,1)+F(1,2)-x-mean for j,x in enumerate(xs)]
    from_graph=[]
    from_bins=[]
    for p in powers:
        out=F(0); prev=F(0); count=0
        for x in xs+[F(n)]:
            hi=count-prev-mean; lo=count-x-mean
            out+=(hi**(p+1)-lo**(p+1))/((p+1)*n)
            count+=1; prev=x
        from_graph.append(out)
        from_bins.append(sum(((d+F(1,2))**(p+1)-(d-F(1,2))**(p+1))/((p+1)*n) for d in mids))
    assert from_graph==from_bins
    assert sum(mids)==0
    assert from_graph[powers.index(2)]==sum(d*d for d in mids)/n+F(1,12)
    return from_graph

rng=Random(20261230)
for n in [5,8,11,41,73]:
    for a in range(10):
        x=[F(rng.randrange(16*n),16) for _ in range(n)]
        m=moments(x,[1,2,3,4,6])
        assert m[0]==0
        shift=F(rng.randrange(9*n),9)
        assert moments([(t+shift)%n for t in x],[1,2,3,4,6])==m
print('50 exact multiplicity/seam/shift graph identities, through sixth moment')

# Bare centered staircase variance from sawtooth covariances Cov(psi(au),psi(bu))
# = gcd(a,b)^2/(12ab), equivalently independent base-41 digit summation.
for n in range(1,35):
    clocks=[1]+[5*41**s for s in range(n)]
    weights=[1]+[8]*n
    var=sum(F(a*b*math.gcd(x,y)**2,12*x*y) for x,a in zip(clocks,weights) for y,b in zip(clocks,weights))
    c=[(1-F(1,41**j))/40 for j in range(1,n+1)]
    sumc2=sum(x*x for x in c)+c[-1]**2/F(41**2-1)
    assert sumc2<=F(n+1,1600)
    vdigits=140*sumc2
    vcov=sum(F(1,12*41**abs(i-j)) for i in range(n) for j in range(n))
    assert vdigits==vcov
    assert var==64*vdigits+F(1,12)+16*sum(F(1,60*41**s) for s in range(n))
    assert abs(var-F(28*n,5))<2
print('34 exact native bare variance/correlations and digit-square/Hoeffding normalizations')
for n in [1,2,3]:
    N=41**n
    # Enumerate native labels for n<=3, verify actual staircase at non-grid rational t.
    xs=[F(0)]
    for s in range(n):
        T=5*41**s
        xs.extend([F(j*N,T) for j in range(T)]*8)
    assert len(xs)==N
    xs.sort()
    import bisect
    avg=F(N,2)-sum(xs)/N
    psi=lambda t:t-t.numerator//t.denominator-F(1,2)
    for k in range(1,30):
        t=F(k*N,67)
        assert bisect.bisect_right(xs,t)-t-avg==-psi(t/N)-8*sum(psi(5*41**s*t/N) for s in range(n))
print('87 exact direct native clock staircase samples at levels 41, 1681, 68921')

# Radial branch sign, finite trace Fourier sum and positive derivative identity.
for n in [5,17,41]:
    xs=[rng.randrange(16*n)/16 for _ in range(n)]
    r=math.exp(-1/n)
    for k in range(13):
        t=n*(k+.37)/13
        logs=sum(cmath.log(1-r*cmath.exp(2j*math.pi*(x-t)/n)) for x in xs)
        series=-sum(r**m/m*cmath.exp(-2j*math.pi*m*t/n)*sum(cmath.exp(2j*math.pi*m*x/n) for x in xs) for m in range(1,60*n))
        assert abs(logs-series)<1e-10
        h=1e-5
        f=lambda t:sum(cmath.log(1-r*cmath.exp(2j*math.pi*(x-t)/n)).imag for x in xs)/math.pi
        pd=sum((1-r*r)/(n*(1-2*r*math.cos(2*math.pi*(t-x)/n)+r*r)) for x in xs)-1
        assert abs((f(t+h)-f(t-h))/(2*h)-pd)<1e-7
print('39 direct branch/Fourier/positive derivative numerical controls')

# Pointwise tail costs and reciprocal-threshold inequality, exact rational grid.
for a in range(20):
    for b in range(20):
        for l in range(1,8):
            s=a+b
            assert s*(s>2*l)<=2*a*(a>l)+2*b*(b>l)
            assert s*(s>2*l)<=2*max(0,s-l)
print('2800 exact tail-cost checks; analytic proof remains separate')

# Exact rational finite level-30--32 intervals, using the previously
# certified bare infinite enclosure and the explicit geometric remainder.
r=F(1,41); n=25
remainder=(1+4*n)*r**n+F(336,41)*r**n*((F(9,5)+4*n)/(1-r)+4*r/(1-r)**2)
assert remainder<F(1,10**36)
assert F('13.3389305')<F('13.33893059909154')-remainder
assert F('13.33893059909155')+remainder<F('13.3389307')
for n,tw,expected,lower,upper,rootlo,roothi,dsqrt in [
    (30,'1.345e-9','.00150479676','13.057','13.624','3.65225005','3.65225009','.03879171'),
    (31,'3.53e-7','.4092153912','9.075','18.421','3.65225005','3.65225009','.63969946'),
    (32,'9.65e-5','115.3288098','0','207.112','3.65225005','3.65225009','10.73912519'),
]:
    N=41**n; J=(N//4).bit_length(); B=8*n+1
    assert 4*2**(J-1)<N<4*2**J
    d=F(41,5)*F(tw)*(558*J+198*B)
    assert d==F(expected)
    # Use independent exact rational root comparisons; values clear the bounds.
    a,b,c=F(rootlo),F(roothi),F(dsqrt)
    assert a*a<F('13.3389305') and b*b>F('13.3389307') and c*c>d
    if a>c: assert (a-c)**2>F(lower)
    assert (b+c)**2<F(upper)
print('PASS exact outward-rational intervals, literal TRACE997 n30,31,32')
