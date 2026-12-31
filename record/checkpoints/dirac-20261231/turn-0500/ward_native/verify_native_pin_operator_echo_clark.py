"""Finite exact Clark coefficients and numeric phase-propagator/resummation tests."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import cmath
import json
import math
import random

def clark(G,d,r=.5):
    tau=2*math.pi;n=G+d
    def phase(t):return G*t+d*(t-2*cmath.phase(1-r*cmath.exp(1j*t)))
    pts=[]
    for j in range(n):
        low,hi=0,tau
        for _ in range(60):
            mid=(low+hi)/2
            if phase(mid)<tau*j:low=mid
            else:hi=mid
        t=(low+hi)/2
        u=cmath.exp(1j*t)
        w=1/(G+d*(1-r*r)/abs(1-r*u)**2)
        pts.append((t,u,w))
    return pts

def bcoeff(v,k,r=F(1,2)):
    if k<0:return F(0)
    return sum(math.comb(v,j)*(-r)**(v-j)*math.comb(v+k-j-1,k-j)*r**(k-j) for j in range(min(v,k)+1))

def moments_and_echo(G,d,N,st):
    pts=clark(G,d)
    assert abs(sum(w for t,u,w in pts)-1)<1e-14
    r=.5
    for z in [0,.16+.3j,.7j,-.77+.13j]:
        I=z**G*((z-r)/(1-r*z))**d
        assert abs(sum(w*(u+z)/(u-z) for t,u,w in pts)-(1+I)/(1-I))<8e-13
        st['Clark_boundary_partial_fractions']+=1
    cur=0
    cl=[]
    for i,(t,u,v) in enumerate(pts):
        cur+=N*v
        nj=(N if i==len(pts)-1 else math.floor(cur))-sum(cl)
        cl.append(nj)
    assert sum(cl)==N
    count=0;wsum=0
    for w,n in zip((p[2] for p in pts),cl):
        count+=n;wsum+=N*w;assert abs(count-wsum)<1.0000001
    means={}
    for m in range(0,4*G+3):
        q=sum(w*u**m for t,u,w in pts)
        rank=sum(n*u**m for (_,u,w),n in zip(pts,cl))
        if m:
            cf=sum(bcoeff(el*d,m-el*G) for el in range(1,m//G+1))
            assert abs(float(cf)-q.conjugate())<1e-12
            assert abs(rank-N*q)<=2*math.pi*m+1e-10
            st['exact_Fourier_coefficients_vs_nodes']+=1
        means[m]=rank/N
    w=min(G-1,2*d+3);h=G
    if w<2:return
    c=1+2*sum(abs(means[k]) for k in range(1,w))
    # Coefficients and Fejer positive average computed independently.
    pol={k:(1-abs(k)/w)*means[h-k]/c for k in range(-w+1,w)}
    def P(z):return sum(val*z**k for k,val in pol.items())
    scalar=0j;diff=0
    for (t,u,mass),n in zip(pts,cl):
        qx=P(u)
        scalar+=n/N*u**(-h)*qx
        diff+=n/N*abs(qx-u**h)**2
    fromcoef=sum((1-abs(k)/w)*abs(means[h-k])**2 for k in pol)/c
    assert abs(scalar-fromcoef)<1e-12
    assert diff<=2*(1-fromcoef)+1e-12
    for j in range(53):
        z=cmath.exp(2j*math.pi*(j+.123)/53)
        qx=P(z)
        other=sum(n/N*u**h*abs(sum((z/u)**kk for kk in range(w)))**2/w for (_,u,_),n in zip(pts,cl))/c
        assert abs(qx-other)<1e-12 and abs(qx)<=1+1e-11
        st['contractive_filter_both_representations']+=1

def cauchybins(st):
    rng=random.Random(310533)
    for n in range(9,35):
        for it in range(4):
            x=[F(rng.randrange(8*n),8) for i in range(n)];bins=[0]*n
            for y in x:bins[int(y)]+=1
            X=sum(v*v for v in bins)
            for radius in [F(1,5),F(1),F(31,10)]:
                P=sum(min((u-v)%n,(v-u)%n)<=radius for u in x for v in x)
                assert P<=(2*math.ceil(radius)+3)*X
                st['exact_pair_bin_convolutions']+=1

def main():
    stats={k:0 for k in ('Clark_boundary_partial_fractions','exact_Fourier_coefficients_vs_nodes','contractive_filter_both_representations','exact_pair_bin_convolutions','power_dispersion_finite_bounds')}
    for G in [7,11,17,29]:
        for d in [1,2,4]:
            moments_and_echo(G,d,10007,stats)
    for v in [1,2,5,10,20,40]:
        for k in range(6*v+1):
            c=bcoeff(v,k)
            assert abs(c)**3*v<=8
            stats['power_dispersion_finite_bounds']+=1
    cauchybins(stats)
    print(json.dumps(stats,sort_keys=True))
if __name__=='__main__':main()
