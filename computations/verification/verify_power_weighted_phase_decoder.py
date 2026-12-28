#!/usr/bin/env python3
"""Independent finite controls for the new weighted-harmonic algebra,
complex phase decoder, and actual finite-mask arrangement. No native W6
analytic input or asymptotic fixed-pin cancellation claimed by replay."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from functools import reduce
from fractions import Fraction as Q
from math import factorial, sqrt
from collections import Counter
import random, cmath

G=list(product(range(4),repeat=2)); O=(0,0)
def plus(a,b):return tuple((x+y)%4 for x,y in zip(a,b))
def neg(a):return tuple(-x%4 for x in a)
def gs(xs):return reduce(plus,xs,O)
def za(a,b):return tuple(x+y for x,y in zip(a,b))
def zm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def zz(a):return sum(x*x for x in a)
def conj(a):return (a[0],-a[1])
def zprod(xs):return reduce(zm,xs,(1,0))
def zsum(xs):return reduce(za,xs,O)
def scale(t,a):return (t*a[0],t*a[1])
def char(u,x):return ((1,0),(0,1),(-1,0),(0,-1))[sum(a*b for a,b in zip(u,x))%4]
def phase(rng,mag):return ((mag,0),(-mag,0),(0,mag),(0,-mag))[rng.randrange(4)]
def fft(f):return {u:zsum(zm(w,conj(char(u,x))) for x,w in f.items()) for u in G}
def fmag(z):return abs(z[0])+abs(z[1]) # pure real or imaginary phase integer
def tocomplex(z):return complex(float(z[0]),float(z[1]))
def unit(z):return z/abs(z) if z else 1+0j

def constants():
    x=Q(2,10000);y=Q(22,100)
    assert x/(1-x)<Q(201,1000000) # -log(1-x)≤x/(1-x)
    assert y**7/(1-y)<(Q(21,100000)-Q(201,1000000))*7
    Hlower=Q(17,10)
    expupper=sum(Hlower**k/factorial(k) for k in range(19))
    expupper+=(Hlower**19/factorial(19))/(1-Hlower/20)
    assert expupper<Q(11,2)<Q(29,5) # 5.8 < 3+2√2 by squaring
    assert (Q(29,5)-3)**2<8
    omega=Q(21,100000)
    assert Hlower/2-omega*2001>Q(2,5)
    assert Hlower/2-omega*2000>Q(2,5)
    print("Exact rational Wiener logarithm ceilings, m≥7 tail and q∈[−1000,1000] both exponent margins > .4.")

def fourier_powers():
    rng=random.Random(9211);count=0
    for _ in range(20):
        w={x:rng.randrange(1,8) for x in G}
        zeta={x:phase(rng,1) for x in G}
        for q in (-3,-1,0,1,2,4):
            for h in (1,2,3):
                a={x:scale(Q(w[x]),zprod([zeta[x]]*h)) for x in G}
                v={x:(Q(w[x])**(q-1),Q(0)) for x in G}
                b={x:zm(a[x],v[x]) for x in G}
                ah,vh,bh=fft(a),fft(v),fft(b)
                for k in G:
                    conv=scale(Q(1,len(G)),zsum(zm(ah[u],vh[plus(k,neg(u))]) for u in G))
                    assert conv==bh[k];count+=1
                upper=max(abs(tocomplex(z)) for z in ah.values())*sum(abs(tocomplex(z)) for z in vh.values())/len(G)
                assert max(abs(tocomplex(z)) for z in bh.values())<=upper+1e-8*max(1,upper)
    print(f"Power/harmonic finite Fourier multiplier: {count} exact rational convolution identities incl inverse and counting weights.")

def decoder():
    rng=random.Random(1912);count=phasechecks=small=zero=0
    for s in (2,3):
        for trial in range(40):
            cs=[rng.choice([1,-1,2]) for _ in range(s)]
            K=[rng.choice([G,[(a,0) for a in range(4)],[(a,a) for a in range(4)],[(0,0),(2,2)]]) for j in range(s)]
            fs=[]
            for X in K:
                x0=rng.choice(X)
                fs.append({x:phase(rng,(1000 if x==x0 else 1) if trial%2 else rng.randrange(1,8)) for x in X})
            Ls=[sum(zz(z) for z in f.values()) for f in fs];den=reduce(lambda a,b:a*b,Ls,1)
            raw={x:zprod(f[y] for f,y in zip(fs,x)) for x in product(*K)}
            fibre={}
            for x in raw:
                eta=gs(tuple(c*t%4 for t in y) for c,y in zip(cs,x))
                fibre.setdefault(eta,[]).append(x)
            totals={eta:zsum(raw[x] for x in xs) for eta,xs in fibre.items()}
            d={eta:max(xs,key=lambda x:zz(raw[x])) for eta,xs in fibre.items()}
            p={x:Q(zz(z),den) for x,z in raw.items()}
            eps=sum(Q(reduce(lambda a,b:a*b,(fmag(f[x])*fmag(f[y]) for f,x,y in zip(fs,u,v)),1),den)
                    for xs in fibre.values() for u,v in product(xs,repeat=2) if u!=v)
            delta=1-sum(p[x] for x in d.values());assert 2*delta<=eps
            l2=sum(Q(zz(za(totals[eta],scale(-1,raw[d[eta]]))),den) for eta in fibre)
            assert l2<=delta+eps
            Z=sum(Q(zz(z),den) for z in totals.values())
            assert abs(Z-1)<=eps
            count+=1
            if Z==0:continue
            R={eta:Q(zz(z),den)/Z for eta,z in totals.items()}
            s0={eta:tocomplex(z)/sqrt(den) for eta,z in totals.items()}
            us={eta:tocomplex(raw[d[eta]])/sqrt(den) for eta in fibre}
            ss={eta:s0[eta]/sqrt(float(Z)) for eta in fibre}
            for eta in fibre:
                assert abs(ss[eta])*abs(unit(ss[eta])-unit(us[eta]))<=2*abs(ss[eta]-us[eta])+1e-12
                zero+=ss[eta]==0
            e2=sum(abs(ss[eta]-us[eta])**2 for eta in fibre)
            for h in (1,2,5,20):
                left=sum(float(R[eta])*abs(unit(ss[eta])**h-unit(us[eta])**h) for eta in fibre)
                assert left<=2*h*sqrt(e2)+1e-10
                phasechecks+=1
            if eps<Q(1,100):small+=1
    # Deliberate exactly cancelled coefficient, and a zero decoder amplitude.
    for a,b in [(0j,1+2j),(2+1j,0j),(0j,0j),(1e-13j,1e-15-1e-13j)]:
        assert abs(a)*abs(unit(a)-unit(b))<=2*abs(a-b)+1e-25
    print(f"Complex decoder: {count} exact rational omitted-amplitude/overlap norm checks; {phasechecks} phase-transfer harmonic checks; {small} near-lossless cases; {zero} exactly cancelled coefficients plus explicit zeros.")

def intervals():
    rng=random.Random(2144);rectchecks=0;cellschecked=0
    for d in (2,4):
        grid=list(product(range(4),repeat=d))
        for _ in range(35):
            rectangles=[]
            for i in range(rng.randrange(1,9)):
                # cyclic half-open interval of arbitrary length incl empty/full
                rectangles.append([(rng.randrange(4),rng.randrange(5)) for j in range(d)])
            inside=lambda x,B:all((y-a)%4<l for y,(a,l) in zip(x,B))
            cuts=[[] for j in range(d)]
            for j in range(d):
                # exact coordinate atoms defined by the interval membership signatures
                dic={}
                for x in range(4):
                    sig=tuple((x-B[j][0])%4<B[j][1] for B in rectangles)
                    dic.setdefault(sig,[]).append(x)
                cuts[j]=list(dic.values())
            cells=[list(product(*axes)) for axes in product(*cuts)]
            literal={x for x in grid if any(inside(x,B) for B in rectangles)}
            selected=[]
            for cell in cells:
                flags={any(inside(x,B) for B in rectangles) for x in cell}
                assert len(flags)==1
                if True in flags:selected+=cell;cellschecked+=1
            assert len(selected)==len(set(selected)) and set(selected)==literal
            assert len(cells)<=len(grid)
            rectchecks+=1
    print(f"Once-counted overlapping cyclic rectangle masks: {rectchecks} exact grid unions via disjoint cells; {cellschecked} selected cells.")

if __name__=="__main__":
    constants();fourier_powers();decoder();intervals()
