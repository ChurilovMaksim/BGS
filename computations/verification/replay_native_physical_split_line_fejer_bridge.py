"""Exact finite arithmetic replay: split-line packet bridge W7–W10.
Checks no asymptotic Gibbs or unknown signed graph estimate.
"""
from collections import Counter
from fractions import Fraction
from math import isqrt


def require(cond, label):
    if not cond:
        raise ArithmeticError(label)


def periodic_summary(n):
    N, T = 7**n, 3*7**(n-1)
    d = 3
    for j in range(1,n):
        roots = [d+a*7**j for a in range(7) if ((d+a*7**j)**2-2) % 7**(j+1) == 0]
        require(len(roots)==1, "unique Hensel lift")
        d = roots[0]
    u = (3+2*d)%N
    orbit = [1]
    for j in range(T-1):
        orbit.append((u*orbit[-1])%N)
    require(len(set(orbit)) == T and u*orbit[-1] % N == 1, "full orbit")
    require(all(a % 7 in (1,2,4) for a in orbit), "three classes")
    require((3*d+4-u*d)%N == 0 and (2*d+3-u)%N == 0, "eigenline")
    R = isqrt((N-1)//14)
    frequencies, products, eff = 0, 0, set()
    for x in range(-R,R+1):
        for y in range(-R,R+1):
            if 0 < 14*(x*x+y*y) < N:
                frequencies += 1
                b = (x*d+y)%N
                require(b % (N//7) != 0, "low-band alias")
                require((y*y-2*x*x) % (N//7) != 0, "anisotropic norm")
                s=n
                while b%7 == 0:
                    b//=7
                    s-=1
                require(s>=2, "order seven excluded")
                eff.add(s)
                if 56*(x*x+y*y) < N:
                    products += 1
    return N,T,d,u,orbit,frequencies,products,eff


def fejer_variance(s):
    # Times six of the real character covariance, checked by exact
    # modular class sums. For s<=4 explicitly count each phase residue.
    N,T,d,u,orb,_,_,_ = periodic_summary(s)
    vals=[]
    for j,a in enumerate(orb):
        b=(a-1)%N
        c=6 if b==0 else (-1 if b%(N//7)==0 else 0)
        if s<=4:
            if b==0:
                require(j==0,"unique zero")
            elif b%(N//7)==0:
                cnt=Counter((b*t//(N//7))%7 for t in orb)
                require(all(cnt[r]+cnt[-r%7]==T//3 for r in (1,2,3)), "seventh real sum")
            else:
                y=b
                scale=1
                while y%7==0:
                    y//=7
                    scale*=7
                n0=N//scale
                cnt=Counter((y*t)%n0 for t in orb)
                # Full seven-lifts kill every term.
                require(all(cnt[k]==cnt[(k+n0//7)%n0] for k in cnt), "coset zero")
        vals.append(c)
    require(sum(vals)==0 and vals[0]==6 and vals.count(-1)==6, "full-period sum")
    cov=0
    var=0
    for h in range(1,T+1):
        var+=6+2*cov
        require(0<=var<=6*h, "variance <= 1/H")
        if h<=T//7:
            require(var==6*h, "short window equality")
        cov+=vals[h%T]
    require(var==0,"complete window")
    return T


def sq(z):
    return z[0]**2+z[1]**2


def dot(z,w):
    return z[0]*w[0]+z[1]*w[1]


def add(z,w):
    return z[0]+w[0],z[1]+w[1]


def sub(z,w):
    return z[0]-w[0],z[1]-w[1]


def mul(c,z):
    return c*z[0],c*z[1]


def check_fejer(T):
    # Arbitrary Gaussian integer samples, all starts, all lengths.
    y=[((j**3+7*j+5)%41-7,(j**4-3*j+11)%31-11) for j in range(T)]
    a=(sum(z[0] for z in y),sum(z[1] for z in y))
    c0=sum(sq(z) for z in y)
    accum=[(0,0)]*T
    lag_total=0
    weighted=0
    for H in range(1,T+1):
        for j in range(T):
            accum[j]=add(accum[j],y[(j+H-1)%T])
        if H>1:
            lag_total+=sum(dot(y[(j+H-1)%T],y[j]) for j in range(T))
            weighted+=lag_total
        energy=sum(sq(sub(mul(T,z),mul(H,a))) for z in accum)
        require(2*T*T*weighted==T*H*H*sq(a)+energy-T*T*H*c0, "W9")
        if H==T:
            require(energy==0, "whole-period coherence")
    return T


def plateau(n):
    # w(m/N)=16·max(0,N−2|2m−3N|)²/N².
    a=b=0
    for m in range(5*n//4,7*n//4+1):
        p=16*max(0,n-2*abs(2*m-3*n))**2
        a+=p
        b+=(m-n)*p
    require(2*b==n*a, "finite plateau reflection")
    rr=1 if n%4==3 else -1
    require(Fraction(a,n**3)==Fraction(8,3)-Fraction(32,3*n**2)-Fraction(8*rr,n**3),
            "finite plateau benchmark")


def doubled_winding_check():
    # L=S^{-1}. The corrected action difference has integral numerator
    # divided by two even when d is not the least period.
    checked = 0
    for d in range(1,16):
        for a in range(-9,10):
            for b in range(-9,10):
                c, d2 = a, b
                for _ in range(d):
                    c, d2 = 3*c-4*d2, -2*c+3*d2
                geometric_half = Fraction(a*d2-b*c,2)
                sign_half = Fraction((a+c)*(b+d2)-2*a*b,2)
                exact = a*d2+Fraction(c*d2-a*b,2)
                require(geometric_half+sign_half==exact and exact.denominator==1,
                        "doubled winding phase")
                w = (a,b)
                action_excess = Fraction(0)
                for copies in range(2,7):
                    c,d2 = w
                    for _ in range(d):
                        c,d2 = 3*c-4*d2, -2*c+3*d2
                    action_excess += Fraction(a*d2-b*c,2)
                    w = a+c,b+d2
                    corrected = action_excess+Fraction(w[0]*w[1]-copies*a*b,2)
                    require(corrected.denominator==1, "full repeated winding phase")
                checked += 1
    return checked


def main():
    for N in range(3,202,2):
        plateau(N)
    for n in range(1,8):
        plateau(7**n)
    mass=Fraction(2*16,4*3)
    first=Fraction(3,2)*mass
    require((mass,first,mass-first)==(Fraction(8,3),4,Fraction(-4,3)), "plateau target")
    low=0
    inner=0
    modes=0
    laws=0
    identities=0
    for n in range(2,8):
        N,T,d,u,orb,frequencies,products,eff=periodic_summary(n)
        low+=frequencies
        inner+=products
        modes+=len(eff)
        laws+=fejer_variance(n)
        if n<=4:
            identities+=check_fejer(T)
    print("PASS n=2..7 low_nonzero=%d inner_nonzero=%d effective_orders=%d "
          "variance_lengths=%d integer_fejer=%d winding_seed_blocks=%d copies_per_block=2..6 W8=3/7 nontrivial_real=-1/6 plateau=-4/3"
          % (low,inner,modes,laws,identities,doubled_winding_check()))


if __name__=="__main__":
    main()
