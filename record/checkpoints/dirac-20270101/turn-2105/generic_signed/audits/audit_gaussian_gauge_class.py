"""Independent exact Pell/gauge/root-sum controls and selected radial pairing."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
from itertools import product
import random, math, json, sympy as sp
from collections import Counter

def main():
 rng=random.Random(3014831);cnt=Counter();a=[1];b=[0]
 for j in range(256):a.append(3*a[-1]+2*b[-1]);b.append(4*a[-2]+3*b[-1])
 # L^j [[a,-b],[-b/2,a]] exact.
 for j in range(257):assert a[j]*a[j]-b[j]*b[j]//2==1
 ps=[]
 for m in (2,4,8,16,32,64,128,256):
    p=a[m//2];g=2*b[m//2];ps.append(p);assert b[m]==g*p and a[m]-1==b[m//2]**2 and math.gcd(a[m]-1,b[m])==g
    d=F(a[m]-1,b[m]);assert d.denominator==p and math.gcd(a[m],b[m])==1
    for _ in range(50):
        q=rng.randrange(p);t=rng.randrange(p);s=(-a[m]*t*pow((a[m]-1)//g,-1,p))%p
        assert ((a[m]-1)*s+a[m]*g*t)%b[m]==0
        assert ((8+d)*s).denominator==p//math.gcd(s,p) # primitive roots by numerator coprime
        cnt['exact_gauge_congruences']+=1
    if m<=32:
        for ell in sp.factorint(p):assert ell%(2*m) in (1,2*m-1) and ell>=2*m-1;cnt['exact_prime_pell_orders']+=1
    if m>=8:
        supp=[(k,l) for l in (-1,0,1) for k in range(-9,10) if l==0 or abs(k)<=8]
        nu=8+d
        assert [(k,l) for k,l in supp if k-l*d==nu]==[(8,-1)]
        for j in range(1,m//2+1):
            v1=F(a[j])-b[j]*d;v2=F(b[j],2)-a[j]*d # L^-j (1,-d)
            w1=F(a[j])-b[j]*d;w2=-F(b[j],2)+a[j]*d # L^j (1,+d)
            for k,l in supp:
                x=k*v1+l*v2;y=k*w1+l*w2
                assert abs(x)<2 and abs(y)<2
                assert (p*x).denominator==1 and (p*y).denominator==1
                assert (p*(x-nu)).denominator==1 and x!=nu
                cnt['exact_low_frequency_and_lattice']+=2
 for j in range(len(ps)):
    for i in range(j):assert math.gcd(ps[i],ps[j])==1;cnt['coprime_clocks']+=1
 # Cyclotomic nonvanishing for integer signed short vector, including composite n.
 z=sp.Symbol('z')
 for n in (3,5,7,9,15,21,25,27,35,45,49,77,121):
    p=min(sp.factorint(n));poly=sp.Poly(sp.cyclotomic_poly(n,z),z,domain=sp.QQ)
    for _ in range(80):
        L=rng.randrange(1,p);idx=rng.sample(range(n),L);sgn=[rng.choice((-1,1)) for _ in idx];s=sp.Poly(sum(c*z**i for c,i in zip(sgn,idx)),z,domain=sp.QQ)
        assert not s.rem(poly).is_zero;cnt['signed_short_root_sum']+=1
 # Exact mixed balanced class moment vs Gaussian radial bound using multisets.
 for p in (2,3,5,9,18,30):
    for r in (1,2,3,4):
      for _ in range(5):
        vals=[rng.randrange(1,10) for _ in range(p)];w=[F(v,sum(vals)) for v in vals]
        from itertools import combinations_with_replacement
        ans=F(0)
        for t in combinations_with_replacement(range(p),r):
            c=Counter(t);num=math.factorial(r)//math.prod(math.factorial(k) for k in c.values());ans+=num*num*math.prod(w[j]**k for j,k in c.items())
        expected=math.factorial(r);assert 0<=expected-ans<=expected*math.comb(r,2)*max(w);cnt['exact_conditional_radial_moments']+=1
 print(json.dumps({'status':'PASS','counts':dict(cnt)},sort_keys=True))
if __name__=='__main__':main()
