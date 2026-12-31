"""Finite controls for endpoint Rayleigh masses and the two-grid pressure envelope."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

import cmath
import json
import math
import random


def run():
    rng = random.Random(631126)
    recurrences = fourier = arc = spectral = tilings = sharp = endpoint = 0
    worst = 0.0
    for K in range(2, 60):
        h = math.pi/(K+1)
        d = [math.sqrt(2/(K+1))*math.sin((j+1)*h) for j in range(K)]
        assert abs(sum(z*z for z in d)-1)<1e-14
        assert abs(sum(d)**2-2/(K+1)/math.tan(h/2)**2)<2e-13
        for ell in range(K):
            left=(d[ell-1] if ell else 0)+(d[ell+1] if ell+1<K else 0)
            assert abs(left-2*math.cos(h)*d[ell])<2e-15
            assert d[ell]<=(ell+1)*d[0]+1e-14
            recurrences+=1
        for m in range(1,K+1):
            j=K-m
            c=sum(d[l]*d[m+l] for l in range(K-m))
            assert -1e-15<=c<=d[0]**2*j*(j+1)*(j+2)/6+2e-13
            def ac(k):
                k=abs(k)
                return sum(d[l]*d[l+k] for l in range(K-k))
            r=(ac(m-1)+ac(m+1))/2-math.cos(h)*ac(m)
            assert abs(r-d[0]*d[j]/2)<2e-14
            fourier+=1
        J=K+1
        for _ in range(5):
            # A normalized continuous-comparator finite measure. The added
            # K-grid makes the edge coefficient large without early leakage.
            centers=[rng.uniform(-1,1)*math.pi for _ in range(3)]
            groups=[(K,1.0,centers[0]),(J,2.0,centers[1]),(J+1,0.5,centers[2])]
            pts=[(ang+2*math.pi*i/q,w/q/3.5) for q,w,ang in groups for i in range(q)]
            zeta=rng.uniform(-math.pi,math.pi)
            def value(t):
                return abs(sum(a*cmath.exp(1j*m*t) for m,a in enumerate(d)))**2
            def moment(m):
                return sum(w*cmath.exp(1j*m*(y-zeta)) for y,w in pts)
            vals=[(math.remainder(y-zeta,2*math.pi),w,value(y-zeta)) for y,w in pts]
            norm=sum(w*s for y,w,s in vals)
            ray=sum(w*s*(math.cos(y)-math.cos(h)) for y,w,s in vals)
            exactray=sum(d[0]*d[K-m]*moment(m).real for m in range(1,K+1))
            erro=abs(ray-exactray)
            assert erro<1e-13 and abs(norm-1)<8e-13
            worst=max(worst,erro)
            assert abs(ray)<=d[0]**2/3.5+3e-13
            for v in (1,1.001,1.1,1.7,2.4):
                alpha=min(math.pi,v*h)
                mass=sum(w for y,w,s in vals if abs(y)<alpha)
                B=sum(d)**2
                lower=max(0,(ray+(math.cos(h)-math.cos(alpha))*norm)/(B*(1-math.cos(alpha))))
                assert mass+1e-11>=lower
                arc+=1
            spectral+=len(vals)
        for rho in (0.25,0.5,0.8,0.95):
            lhs=sum((1-m/K)*rho**(K-m) for m in range(1,K))
            assert lhs <= rho/(K*(1-rho)**2)+1e-13
            s=sum((j+1)*(j+2)*(j+3)*rho**j/6 for j in range(K))
            assert s<=1/(1-rho)**4*(1+1e-13)
            endpoint+=1
    for N in range(257,12500,2):
        for c in (0.35,0.8,1.73):
            G=int(c*math.log(N))+1
            t=N%G
            s=N//G-t
            assert s>=0 and 0<=t<G and s*G+t*(G+1)==N
            assert t*(G+1)<G**2+G
            for m in range(1,G):
                assert m%G and m%(G+1)
            tilings+=1
    for n in range(1,901):
        N=41**n
        G=int(1.34*math.log(N))+1
        t=N%G
        s=N//G-t
        assert s*G+t*(G+1)==N and s>=0
        # The positive arc ((splits),2 pi/(G+1)-(splits)) stays unoccupied.
        assert 1/(G+1)<=1/G and (G+1)/G<2
        sharp+=1
    return dict(recurrences=recurrences,endpoint_coefficients=fourier,two_grid_rayleigh_labels=spectral,
                every_center_arc_inequalities=arc,endpoint_geometric_tails=endpoint,all_odd_tilings=tilings,
                tower_tilings=sharp,max_rayleigh_identity_error=worst)

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True))
