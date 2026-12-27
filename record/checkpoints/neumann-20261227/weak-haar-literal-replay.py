#!/usr/bin/env python3
"""Finite arithmetic gates for the all-charge n=34,35,36 long-orbit packet.
Stdlib exact rationals for claimed constants; optional NumPy structural tests
do not establish the analytic Schur/transfer/whole stationary argument."""
from collections import Counter
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import itertools

p = 41
U = [pow(37,j,41) for j in range(5)]
assert sorted(U)==[1,10,16,18,37]
assert 58**2 % (41**2) == 2 and pow(119,5,41**2)==83
assert not set(U).intersection({(-u)%p for u in U})

# A certified pi bracket via Machin's identity and the alternating series.
def at_series(d,n):
    return sum(Q((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(n))
piL,piU=Q(314159,100000),Q(314160,100000)
assert piL < 16*at_series(5,12)-4*at_series(239,13)
assert 16*at_series(5,13)-4*at_series(239,12) < piU
def cosupper(k):
    u=Q(2*min(k,p-k),p); x=u*piL; y=u*piU
    return 1-x*x/2+y**4/24-x**6/720+y**8/40320
cs=list(map(cosupper,range(p)))
lo_max=max(sum(cs[(a*u+b*pow(u,-1,p))%p] for u in U)/5
           for a,b in itertools.product(range(p),repeat=2) if a or b)
assert lo_max==Q(4703760435850686122199819569372472277018686647,
                 5614400551725703125000000000000000000000000000)
assert lo_max<Q(837803,10**6)
print("Conductor-one upper mean certificate:",lo_max, "<0.837803")

# e>8/3 and log(10)<2.303 by finite exponential sums, so no
# floating logs enter any accuracy assertion.
assert sum(Q(1,factorial(i)) for i in range(6))>Q(8,3)
assert Q(8,3)**135>5*p**35
assert sum(Q(2303,1000)**j/factorial(j) for j in range(19))>10
for n,c,Ibar,dbar,L,radseed,lower,upper,decgoal,logP in [
    (34,Q(46,1000),Q(92001,10**6),Q(901,1000),3*10**44,
     Q(477,1000),Q(28,100),Q(228,1000),516,Q(5611,20)),
    (35,Q(1,1000),Q(2001,10**6),Q(133,1000),10**43,
     Q(703,10**4),Q(20,100),Q(6,1000),10**6,Q(286)),
    (36,Q(1,1000),Q(2001,10**6),Q(133,1000),10**43,
     Q(703,10**4),Q(20,100),Q(20,1000),8*10**10,Q(289))]:
    N=p**n; H=5*p**(n-1); beta=Q(N,10**80)
    assert Q(200002,100000)*c<=Ibar and Q(42,10)**2*c<=dbar**2
    assert 0<beta<=Q(1,10**12) and 2*5*p**2/L<Q(1,10**6)
    assert lo_max+Q(2*5*p**2,L)<Q(838,1000) and L<H
    r=(n+2)//3
    bh=Q(2,205)+Q(3*p**(2*r)*137,L)
    mix=Q(2,10**7)
    mixfour=Q(2*N,L*L)+Q(p*(1+16*n),5*L)
    assert mixfour < mix**4
    low=Q(4)-2*(1+Q(838,1000)+2*bh+Q(1,10**6))-4*mix
    assert 2*Q(2*p**6,N)<Q(1,10**6) and low>lower
    assert Q(405,1000)*radseed**2>=Ibar
    up=(radseed+4*L*beta**2*dbar)**2
    assert up<upper<lower
    pref=Q(34*10**8,c)*N**4/beta**2
    expo=c*beta**2*(Q(5*N,4)-1)
    assert pref**logP.denominator<10**logP.numerator
    assert expo>(decgoal+logP)*Q(2303,1000)
    print(f"n={n}: bH<{float(bh):.7g}, bm^4<{float(mixfour):.4g}, "
          f"arc lower>{float(low):.9f}, near-mode upper<{float(up):.9f}, "
          f"log10(channel error)<-{decgoal}")

# Restricted energy and matched difference congruence, exact data on a smaller
# tower slice (supplementary consistency test, no extrapolation).
for n,L in [(2,100),(3,225)]:
    N=p**n; k=17
    for s in range(1,n):
        matches=[k+j*p**s for j in range(p) if (k+j*p**s)**2%(p**(s+1))==2]
        assert len(matches)==1
        k=matches[0]
    m=(3+2*k)%N
    U0=[pow(m,j,N) for j in range(L)]
    O=[(u,pow(u,-1,N)) for u in U0]
    diffs=Counter(((x[0]-y[0])%N,(x[1]-y[1])%N) for x in O for y in O)
    E=sum(d*d for d in diffs.values())
    assert E<=2*L**2+Q(p*(1+16*n)*L**3,5*N)
    for i in range(min(65,L)):
        for j in range(min(65,L)):
            if i==j: continue
            d=(U0[i]-U0[j])%N; v=0
            while d%(p**(v+1))==0: v+=1
            q=p**(n-v); expord=5*p**(n-v-1)
            for x in U0[:45]:
                y=(x-d)%N
                if y==0 or y%p==0: continue
                if (pow(x,-1,N)-pow(y,-1,N)-O[i][1]+O[j][1])%N==0:
                    assert (x-U0[i])%q==0
    print("Exact hyperbola residual:",n,L,E)

# Test the quadratic stationary reduction, including a coalescing discriminant,
# and the four-leg opposite charts at small dimensions, if NumPy is installed.
try:
    import numpy as np
except ImportError:
    print("NumPy structural replays not requested/available; exact gates passed.")
    raise SystemExit(0)

def split_replay(prime,s,base,terms):
    q=prime**s; H=len(terms)
    omega=np.exp(2j*np.pi*np.arange(q)/q)
    u=terms; inv=[pow(t,-1,q) for t in u]
    # FFT computes *all* multiplicative twists at once.
    for a,b in [(1,0),(0,1),(1,1),(1,-1),(1,prime),(prime,1),(2,3),(-7,1)]:
        if a%prime==b%prime==0:continue
        fft=np.fft.fft(omega[[(a*t+b*v)%q for t,v in zip(u,inv)]])
        assert max(abs(fft))<=3*prime**(2*((s+2)//3))+.00001
        half=5*prime**(s//2-1) if prime==41 else prime**(s//2-1)
        assert abs(fft[0])/H<=2/half+1e-10
for prime,s,base in [(5,6,6),(5,7,6),(41,3,119)]:
    q=prime**s; h=(1 if prime!=41 else 5)*prime**(s-1)
    terms=[1]
    for j in range(h-1):
        terms.append(terms[-1]*base%q)
    assert len(set(terms))==h
    split_replay(prime,s,base,terms)
    print("Small stationary all-twist tests:",prime,s,h)

N=7; rng=np.random.default_rng(4134);om=np.exp(2j*np.pi/N)
W={}
for a,b in itertools.product(range(N),repeat=2):
    QW=np.zeros((N,N),complex)
    for k in range(N):QW[(k+a)%N,k]=om**((b*(k+a*pow(2,-1,N)))%N)
    W[a,b]=QW
S=np.eye(N*N).reshape(N,N,N,N).transpose(1,0,2,3).reshape(N*N,N*N)
I=np.eye(N);J=np.eye(N*N)
def inner(a,b):return np.vdot(a,b)/(N*N)
g=rng.standard_normal((N*N,N*N))+1j*rng.standard_normal((N*N,N*N))
g-=inner(J,g)*J
sw=S-inner(J,S)*J;g-=inner(sw,g)/inner(sw,sw)*sw
g/=inner(g,g).real**.5
vs=[(1,0),(3,4),(2,2),(4,5),(0,1)]
M=sum(np.kron(W[v].conj().T,W[v]) for v in vs)/len(vs)
dg=sum(inner((np.kron(W[v],I)+np.kron(I,W[v]))@g-g@(np.kron(W[v],I)+np.kron(I,W[v])),
             (np.kron(W[v],I)+np.kron(I,W[v]))@g-g@(np.kron(W[v],I)+np.kron(I,W[v]))).real
       for v in vs)/len(vs)
sam=2*(inner(g,M@g).real+inner(g,g@M).real)
op=0.; norm1=0.;norm2=0.
V=list(W)
for a in V:
    # conjugation phase is cosine independent of symplectic sign.
    h=lambda t:sum(np.cos(2*np.pi*(x*t[1]-y*t[0])/N) for x,y in vs)/len(vs)
    for b in V:
        z=np.kron(W[a],W[b]); c1=abs(inner(z,g))**2; c2=abs(inner(z@S,g))**2
        norm1+=c1;norm2+=c2;op+=(h(a)+h(b))*(c1+c2)
assert max(abs(norm1-1),abs(norm2-1),abs(dg-(4+sam-2*op)))<1e-9
v1,v2=(1,3),(5,4);d=(2,6)
def basal(a,d):return np.kron(W[a],W[tuple((x-y)%N for x,y in zip(d,a))])
assert abs(abs(inner(basal(v1,d),basal(v2,d)@S))-1/N)<1e-10
assert abs(inner(basal(v1,d),basal(v2,(3,6))@S))<1e-10
print("Four-leg Frobenius reconstruction residual:",abs(dg-(4+sam-2*op)))
