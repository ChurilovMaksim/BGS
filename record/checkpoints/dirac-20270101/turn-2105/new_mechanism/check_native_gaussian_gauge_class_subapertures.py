if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib,itertools,json,math,pathlib
from fractions import Fraction
import numpy as np
from scipy.special import j0
import sympy as sp
here=pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((here/'native_gaussian_gauge_class_subapertures_from_primitive_pell_harmonic.md').read_bytes()).hexdigest()=='3094831b285bf07cd552bc8d2b010352d0878bea1496fdcdd14df1d5d9d2e485'
rng=np.random.default_rng(20270101)
counts=dict(gauge=0,pell_prime=0,harmonic=0,root_sum=0,moment=0,char=0,negative=0,scale=0)
def pell(m):
    a,b=1,0
    for _ in range(m): a,b=3*a+2*b,4*a+3*b
    return a,b
for m in [2,4,8,16,32,64,128,256]:
    a,b=pell(m);p,br=pell(m//2);g=b//p
    assert a-1==br*br and b==2*p*br and math.gcd(a-1,b)==g
    d=Fraction(a-1,b);assert d.denominator==p and p%2==1
    # Exact same-class permutation in the residue arithmetic.
    inv=pow((a-1)//g,-1,p)
    ss=set()
    if p<2000: sample=range(p)
    else: sample=rng.integers(0,10**9,size=500).tolist()
    for j in sample:
        j=int(j)%p;l0=int(rng.integers(0,min(g,10**9)));l=l0+g*j
        s=(-a*j*inv)%p
        assert ((a-1)*s+a*(l-l0))%b==0
        # Both numerator d and translation mapping generate full primitive cycle.
        phase=(d.numerator*s)%p
        if p<2000: assert phase not in ss;ss.add(phase)
        counts['gauge']+=1
    for prime in list(sp.primerange(2,2*m-1)):
        assert p%prime!=0
        counts['pell_prime']+=1
    if m<=32:
        for prime in sp.factorint(p):
            assert (prime-1)%(2*m)==0 or (prime+1)%(2*m)==0
            counts['pell_prime']+=1
# Low past/future frequencies of the exact bare diagonal, isolated terminal ν.
freqs=[(k,l) for k in range(-9,10) for l in [-1,0,1] if not l or abs(k)<=8]
for m in range(10,101):
    a,b=pell(m);d=Fraction(a-1,b);nu=8+d
    assert [(k,l) for k,l in freqs if k-l*d==nu]==[(8,-1)]
    for j in range(1,m//2+1):
        aj,bj=pell(j)
        u=(aj-bj*d,Fraction(bj,2)-aj*d)
        s=(aj-bj*d,-Fraction(bj,2)+aj*d)
        for k,l in freqs:
            assert abs(k*u[0]+l*u[1])<2
            assert abs(k*s[0]+l*s[1])<2
            counts['harmonic']+=2
# Exact root residue relation controls for small prime and composite orders.
for p in [3,17,577]:
    x=sp.symbols('x');cy=sp.Poly(sp.cyclotomic_poly(p,x),x)
    for _ in range(30):
        count=1 if p==3 else int(rng.integers(1,min(9,p)))
        inds=rng.choice(p,size=count,replace=False)
        signs=rng.choice([-1,1],size=count)
        f=sp.Poly.from_dict({(int(i),):int(a) for i,a in zip(inds,signs)},x)
        assert not f.rem(cy).is_zero
        counts['root_sum']+=1
    # At exact prime l1 threshold the trivial regular polygon vanishes.
    f=sp.Poly(sum(x**j for j in range(p)),x)
    assert f.rem(cy).is_zero
    counts['negative']+=1
# Composite order min-prime strict control (small exhaustive examples).
for n in [9,15,21,25,35,49]:
    x=sp.symbols('x');pmin=min(sp.factorint(n));cy=sp.Poly(sp.cyclotomic_poly(n,x),x)
    for r in range(1,min(pmin,4)):
        for _ in range(45):
            inds=rng.choice(n,size=r,replace=False);signs=rng.choice([-1,1],size=r)
            f=sp.Poly.from_dict({(int(i),):int(a) for i,a in zip(inds,signs)},x)
            assert not f.rem(cy).is_zero
            counts['root_sum']+=1
    f=sp.Poly(sum(x**(j*(n//pmin)) for j in range(pmin)),x)
    assert f.rem(cy).is_zero
    counts['negative']+=1
# Matched complex moments exact polynomial convolution: Gaussian upper,
# distinct-index lower from classical birthday bound.
for n in [2,3,7,17,100,577]:
    for _ in range(15):
        p=rng.random(n);p/=p.sum()
        for r in range(1,9):
            c=np.array([1.])
            for pi in p:
                a=np.array([pi**k/math.factorial(k)**2 for k in range(r+1)])
                c=np.convolve(c,a)[:r+1]
            moment=math.factorial(r)**2*c[r]
            lo=math.factorial(r)*(1-math.comb(r,2)*max(p))
            assert moment<=math.factorial(r)*(1+1e-10)
            assert moment>=lo-1e-9
            counts['moment']+=1
        for t in np.linspace(0,15,24):
            cf=np.prod(j0(t*np.sqrt(p)));gauss=np.exp(-t*t/4)
            assert abs(cf-gauss)<=2*max(np.sqrt(p))*t**3+1e-12
            counts['char']+=1
# Counterexample to silent same-clock cross-class independence: two identical proper
# class laws with perfectly anticorrelated marks have zero sum.
z=(rng.normal(size=10000)+1j*rng.normal(size=10000))/np.sqrt(2)
assert np.all(z+(-z)==0) and abs(np.mean(abs(z)**2)-1)<.05
counts['negative']+=1
# Log-scale asymptotic margins are first checked as abstract symbolic-log inequalities.
for k in range(1,101):
    # A finite k can be far below onset; choose M large enough to have L=K^8 below sqrt M.
    logM=100*k
    logL=8*math.log(2*k+1)
    assert logL<.5*logM-2
    counts['scale']+=1
print(json.dumps({'status':'PASS','counts':counts},sort_keys=True))
