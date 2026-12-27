#!/usr/bin/env python3
"""Independent arithmetic and stationary-phase replay for F8 up to n=41.
Claims use rationals only; optional small finite Fourier tests are numerical."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import math

p=41
L=10**42
den=lambda s:5*p**(s-1)
assert sum(Q(1,factorial(i)) for i in range(6))>Q(8,3)
assert Q(8,3)**155>2*den(41)
logfactor=157                 # 2+log(2H_s)<157
assert sum(Q(2303,1000)**j/factorial(j) for j in range(19))>10
# Uniform cut K=V[p^11].
assert Q(2*den(11),L)+Q(837803,10**6)<Q(838,1000)
# 58 p^{-t/2} <= 58 p^-3 for t>=6; P/p^t monotone in s.
bmax=Q(58,p**3)+Q(17*41*5*p**20*logfactor,L)
assert bmax<Q(1,1000)
bF8=Q(58,p**3)+Q(17*41*5*p**20*160,L)
assert bF8<Q(943,10**6)
for n in range(34,42):
    N=p**n;B=Q(N,10**80)
    assert 0<B<=Q(1,10**12)
    assert L<den(n)
    assert (2*Q(2*p**22,N))<Q(1,10**6)
    bmix=Q(5,100000)
    assert Q(2*N,L*L)+Q(p*(1+16*n),5*L)<bmix**4
    lower=4-2*(1+Q(838,1000)+2*bmax+Q(1,10**6))-4*bmix
    assert lower>Q(319,1000)
    # Check F8's alternative sum-pair energy and its looser original chart inequality.
    assert L**2>N and Q(2*N,L*L)+Q(148*n,L)<Q(41,10**6)**4
    directF8=4-8*Q(1,1000)-2*(1+Q(84,100))*(1+Q(2*p**22,N))-4*Q(41,10**6)
    assert Q(311,1000)<directF8<Q(312,1000)  # pre-correction diagnostic
    correctedF8=4-8*Q(943,10**6)-2*(1+Q(84,100))*(1+Q(2*p**22,N))-4*Q(41,10**6)
    assert Q(312,1000)<correctedF8
    c=Q(46,1000) if n==34 else Q(1600,B*B*N)
    assert 0<c<=Q(46,1000)
    assert Q(2223,1000)**2>Q(200002,100000)/Q(405,1000)
    upper=c*(Q(2223,1000)+Q(168,10)*L*B**2)**2
    assert upper<Q(228,1000) if n==34 else upper<Q(1,10000)
    assert upper<lower
    if n==34:
        P=Q(34*10**8,c)*N**4/B**2
        expo=c*B**2*(Q(5*N,4)-1)
        assert P**20<10**5611 and expo>(516+Q(5611,20))*Q(2303,1000)
        tar=516
    else:
        P=Q(34*10**8,1600)*N**5
        expo=2000-Q(1600,N)
        assert P==Q(34*10**8,c)*N**4/B**2
        assert expo==c*B**2*(Q(5*N,4)-1)
        # use 1/100 decade bins. Avoid converting huge rationals to float.
        lo,hi=0,50000
        while hi-lo>1:
            mid=(lo+hi)//2
            if P**100 < 10**mid: hi=mid
            else: lo=mid
        logPcap=Q(hi,100)
        tar=math.floor(expo/Q(2303,1000)-logPcap)
        assert tar>=531
    print(f"n={n}: |beta|<={float(B):.5g}, c={float(c):.7g}, "
          f"lower>{float(lower):.8f}, upper<{float(upper):.11g}, "
          f"log10(error)<-{tar} by exact inequalities")
print("Worst-case high cap across requested range:",float(bmax))

# Adversarial elementary stationary test: numerical *all-frequency* DFT is
# compared to the exact number of stationary residue roots for every twist,
# for both odd order residue subgroup and purely principal subgroup.
try: import numpy as np
except ImportError:
    print("NumPy absent, structural DFT replay skipped; all exact gates passed.")
    raise SystemExit(0)

def replay(p,s,mu,e):
    mod=p**s; H=e*p**(s-1); k=(s+1)//2;t=s-k;pt=p**t
    lift=pow(mu,e*p**(k-1),mod)
    assert (lift-1)%p**k==0
    al=((lift-1)//p**k)%pt
    gamma=pow(al,-1,pt)
    # Check EXACT twist parameter for arbitrary principal subgroup element.
    for y in range(pt):
        j=gamma*y%pt
        assert pow(lift,j,mod)==(1+p**k*y)%mod
    U=[1]
    for j in range(1,H):U.append(mu*U[-1]%mod)
    assert len(set(U))==H and pow(mu,H,mod)==1
    inv=[pow(u,-1,mod) for u in U]
    S=np.exp(2j*np.pi*np.arange(mod)/mod)
    reps=np.arange(H)
    worst=0
    for A,B in [(1,0),(0,1),(p,1),(1,p),(1,1),(1,-1),(4,-4),(2,3),(p+1,2*p-1)]:
        # Count all unit roots of A u^2 + gamma h u - B (mod pt) in one pass.
        rt=[0]*pt
        for u in range(pt):
            if u%p:rt[((B*pow(u,-1,pt)-A*u)*al)%pt]+=1
        phase=S[[(A*u+B*x)%mod for u,x in zip(U,inv)]]
        twisted=np.fft.ifft(phase)
        for h,z0 in enumerate(twisted):
            assert abs(z0)<=p/e/pt*rt[h%pt]+1e-10
            if rt[h%pt]==0: worst=max(worst,abs(z0))
        for j in range(1,t+1):
            qj=p**j;dj=p**((j+1)//2)
            bad={h%dj for h in range(qj) if (gamma*gamma*h*h+4*A*B)%qj==0}
            assert len(bad)<=2
        for length in (29,H//3,H+7,2*H+3):
            block=np.array([0.] * H,complex)
            for i in range(length):block[(i+7)%H]+=1/length
            reconstructed=np.sum(twisted*np.fft.fft(block))
            direct=sum(phase[(i+7)%H] for i in range(length))/length
            assert abs(direct-reconstructed)<3e-10
            for j in [1,t]:
                dj=p**((j+1)//2)
                for a in range(min(7,dj)):
                    # Compare exact finite geometric interval weights (including
                    # zero frequency) against one representative + harmonic tail.
                    actual=sum(abs(np.fft.fft(block)[a::dj]))
                    assert actual<=1+H/(length*dj)*(2+math.log(2*H))+1e-8
    print("All twist roots and residue-class kernel masses:",p,s,H,
          "largest empty-stationary Fourier residue",float(worst))
for it in [(5,6,6,1),(5,7,6,1),(7,5,2,3),(41,3,119,5)]:
    replay(*it)
