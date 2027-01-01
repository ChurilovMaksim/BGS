if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib,itertools,json,math,pathlib
from fractions import Fraction
import numpy as np
import mpmath as mp
here=pathlib.Path(__file__).resolve().parent
src=here/'native_intrinsic_spatial_phase_circularization_and_robust_tensor_interactions.md'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='bff26b34e345efc77920b4e0fc0226a9daff9b8567a52986e5c55ca544b0b830'
mp.mp.dps=100
t=mp.mpf(10)**-80/(2*mp.pi);R=mp.mpf(10)**22
err=2*(10**27*mp.sqrt(t)+mp.mpf('1e-14'))+mp.mpf('4e-14')+2*10**10*6*10**10*t*R+10**10*mp.sqrt(3*10**10*t*R)
assert err<mp.mpf('1e-12')
lam=3+2*mp.sqrt(2);nu=8+1/mp.sqrt(2)
c_u=(2*mp.pi*nu)**2/800*4
c1=(2*mp.pi*nu)**2/800/lam**2
c2=(2*mp.pi*7)**2*mp.mpf('.45')/lam**2
assert c_u>11 and min(c1,c2)>mp.mpf('.08')
assert (1-1/mp.sqrt(2))/lam>mp.mpf('.04')
assert 10/lam**2<mp.mpf('.4')
counts=dict(pell=0,occupation=0,stable_chord=0,frequency=0,coset=0,tensor=0,negative=0)
# Work in exact integers for moderate Pell tower. Include all 5-way bounded occupations.
def powL(m):
    a,b=1,0
    for _ in range(m): a,b=3*a+2*b,4*a+3*b
    return a,b
ps=[];ks=[]
for j in range(1,11):
    r=2**(j-1); a,b=powL(r); A,B=powL(2*r)
    assert a*a-(b*b)//2==1 and A-1==b*b and B==2*a*b
    assert Fraction(-2*(A-1),B)==Fraction(-b,a)
    assert Fraction(-b,a).denominator==a>1 and a%2==1
    for p in ps: assert math.gcd(a,p)==1
    counts['pell']+=len(ps)+5;ps.append(a);ks.append(Fraction(-b,a))
for starts in range(4):
    p=ps[starts+1:starts+5]; k=ks[starts+1:starts+5]
    for v in itertools.product(range(-3,4),repeat=4):
        value=sum((c*z for c,z in zip(v,k)),Fraction(0))
        assert (value==0)==(not any(v))
        counts['occupation']+=1
# Low-frequency adversary: nontrivial balanced endpoint measure invisible to the first-order p supports.
# Differences of quarter-circle pairs, momentum frequencies odd or multiple of 4.
for j in range(9):
    a,b=powL(j)
    for k in range(-8,9):
      for l in [-1,0,1]:
        freq=k*b+l*a
        assert freq%4!=2
        # exact character difference 1+(-1)^f -(i^f+(-i)^f)
        assert abs(1+(-1j)**(2*(freq%4))-(1j)**(freq%4)-(-1j)**(freq%4))<1e-12
        counts['negative']+=1
# Stable harmonic differences exactly 1 apart: random rational and extremely small shifts.
for q in range(1,2001):
    for d in [mp.mpf(q)/4000,mp.mpf(q)/4000*mp.mpf(10)**-70]:
        a=abs(mp.exp(2j*mp.pi*29*d)-1);b=abs(mp.exp(2j*mp.pi*28*d)-1)
        assert max(a,b)>=2*d
        counts['stable_chord']+=1
freqs=[]
for j in range(1,8):
    for k in range(-9,10):
        for l in [-1,0,1]:
            if l!=0 and abs(k)>8:continue
            freqs.append((j,k,l,(k+mp.mpf(l)/mp.sqrt(2))/lam**j))
for target in [(1,8,1),(1,7,0)]:
    f=next(d[-1] for d in freqs if d[:3]==target)
    for j,k,l,x in freqs:
        if (j,k,l)!=target:
            assert abs(f-x)>mp.mpf('.04')
            counts['frequency']+=1
# Independent discrete-group occupation symmetry incl dependence of amplitudes/phase base.
rng=np.random.default_rng(20270101)
pp=[3,17,577] # exact powers-two Pell denominators.
for _ in range(30):
    base=rng.normal(size=3)+1j*rng.normal(size=3)
    for e in itertools.product(range(-2,3),repeat=3):
        value=1+0j
        for p,a,c in zip(pp,base,e):
            vals=a*np.exp(2j*np.pi*np.arange(p)/p)
            value*=np.mean(vals**c) if c>=0 else np.mean(vals.conj()**(-c))
        if any(e): assert abs(value)<1e-8
        counts['coset']+=1
# Exact stationary tensor feature identity and raw monomial as F_r x tensor v.
for n in range(3,8):
    for r in range(1,4):
        z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));U,_=np.linalg.qr(z)
        C=np.abs(U)**2-np.ones((n,n))/n
        F=C.copy()
        for _ in range(1,r): F=np.einsum('xi,xj->xij',F,C).reshape(n,-1)
        assert np.max(np.abs(F@F.T-(C@C.T)**r))<1e-12
        for l in range(12):
            vs=rng.normal(size=(r,n))+1j*rng.normal(size=(r,n))
            v=vs[0]
            prod=C@vs[0]
            for a in vs[1:]:v=np.kron(v,a);prod=prod*(C@a)
            assert np.max(np.abs(F@v-prod))<1e-10
            counts['tensor']+=1
print(json.dumps({'status':'PASS','counts':counts,'parameter_error_bound':mp.nstr(err,20),'terminal_coefficient_floor':mp.nstr(c_u,20),'stable_coefficient_floor':mp.nstr(min(c1,c2),20)},sort_keys=True))
