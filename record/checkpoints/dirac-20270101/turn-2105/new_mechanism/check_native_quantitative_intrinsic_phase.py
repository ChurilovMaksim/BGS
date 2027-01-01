if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import hashlib,itertools,json,math,pathlib
from fractions import Fraction
import numpy as np
import mpmath as mp
here=pathlib.Path(__file__).resolve().parent
src=here/'native_quantitative_intrinsic_unit_phases_via_pell_and_hilbert_cubes.md'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='8518b447d7d272ebd4ab3ba2edafdcd51a89432b5aa2975af78031b35d3e1ab5'
rng=np.random.default_rng(20270101)
counts=dict(pell=0,occupation=0,cube=0,overlap=0,elimination=0,fejer=0,bernstein=0,negative=0,scales=0)
P=[1];Q=[0]
for m in range(1,111):
    P.append(P[-1]+2*Q[-1]);Q.append(P[-2]+Q[-1])
    assert P[m]**2-2*Q[m]**2==(-1)**m
    if m%2:
        a=P[m]**2+2*Q[m]**2;b=4*P[m]*Q[m]
        assert Fraction(-2*(a-1),b)==Fraction(-P[m],Q[m]) and Fraction(-P[m],Q[m]).denominator==Q[m]
    for n in range(1,m+1):
        assert math.gcd(Q[m],Q[n])==Q[math.gcd(m,n)]
        counts['pell']+=1
pr=[3,5,7,11,13,17,19,23,29,31]
for _ in range(3000):
    clocks=rng.choice(pr,size=4,replace=False)
    c=[int(e) for e in rng.integers(-10000,10001,size=4)]
    v=sum((Fraction(-P[m]*z,Q[m]) for m,z in zip(clocks,c)),Fraction(0))
    if any(z%Q[m] for m,z in zip(clocks,c)):
        assert v
    if not v: assert all(z%Q[m]==0 for m,z in zip(clocks,c))
    counts['occupation']+=1
for m,n in itertools.combinations(pr,2):
    # Adverse: a genuinely balanced modular occupation can have nonzero counts and zero curvature.
    c=Q[m]*P[n];d=-Q[n]*P[m]
    assert Fraction(-P[m]*c,Q[m])+Fraction(-P[n]*d,Q[n])==0
    assert c%Q[m]==0 and d%Q[n]==0
    counts['negative']+=1
# Exact overlap identity and Hilbert cube construction under actual accepted shifts.
for W in [32,64,128,256]:
    for q in range(75):
        freqs=rng.uniform(-1,1,size=5); sigma=.001
        S=set(np.flatnonzero(rng.random(W)<.9));original=set(S);hs=[]
        for i in range(1,5):
            H=[h for h in range(-W+1,W) if abs(np.exp(2j*np.pi*h*(freqs[0]-freqs[i]))-1)>=sigma]
            all_overlap=sum(sum(j+h in S for j in S) for h in range(-W+1,W))
            assert all_overlap==len(S)**2
            counts['overlap']+=1
            if not S:break
            h=max(H,key=lambda h:sum(j+h in S for j in S))
            T={j for j in S if j+h in S}
            bad=(2*W-1)-len(H)
            # Exact deterministic averaging bound without requiring tiny theoretical eta_E W in the fixture.
            assert len(T)*len(H)>=len(S)**2-bad*len(S)
            S=T;hs.append(h)
        if len(hs)!=4 or not S:continue
        j=min(S)
        cube=[j+sum(h for k,h in enumerate(hs) if mask>>k&1) for mask in range(1<<len(hs))]
        assert all(z in original for z in cube)
        counts['cube']+=1
        coeff=rng.normal(size=5)+1j*rng.normal(size=5)
        f=lambda x:np.sum(coeff*np.exp(2j*np.pi*freqs*x))
        lhs=0j
        for mask,n0 in enumerate(cube):
            mult=1+0j
            for k,h in enumerate(hs):
                if not(mask>>k&1):mult*=-np.exp(2j*np.pi*freqs[k+1]*h)
            lhs+=mult*f(n0)
        rhs=coeff[0]*np.exp(2j*np.pi*freqs[0]*j)
        for k,h in enumerate(hs):
            rhs*=np.exp(2j*np.pi*freqs[0]*h)-np.exp(2j*np.pi*freqs[k+1]*h)
        assert abs(lhs-rhs)<1e-10
        counts['elimination']+=1
# Fejer estimate and scalar bad-shift count.
for W in [31,128,937,4096]:
    hs=np.arange(-W+1,W)
    for H in [8,17,41,97]:
        sigma=1/H
        for _ in range(25):
            theta=rng.random()
            dr=np.abs(np.arange(1,H+1)*theta-np.rint(np.arange(1,H+1)*theta));mind=dr.min()
            d=np.abs(hs*theta-np.rint(hs*theta))
            bad=np.count_nonzero(np.abs(np.exp(2j*np.pi*hs*theta)-1)<sigma)
            assert np.all(d[np.abs(np.exp(2j*np.pi*hs*theta)-1)<sigma]<=1/(2*H)+1e-14)
            # Explicit universal count with wide safety constant.
            assert bad<=100*W*sigma+100/mind
            counts['fejer']+=1
# Rational-frequency adversary: same two phases can cancel on exactly half the samples.
for W in range(2,202,2):
    j=np.arange(W)
    f=1+np.exp(1j*np.pi*j)
    assert np.count_nonzero(np.abs(f)<1e-10)==W//2
    assert np.count_nonzero(np.abs(np.exp(1j*np.pi*j)-1)<1e-10)==W//2
    counts['negative']+=1
# Coordinate polynomial factors s and 1-s l1 coefficient norm and Bernstein expected approximation.
for A in [1,2,10,100]:
    for n in [2,8,32,128]:
      for _ in range(20):
        x=rng.random()
        vals=np.linspace(0,1,n+1)
        coef=np.array([math.comb(n,k)*x**k*(1-x)**(n-k) for k in range(n+1)])
        expect=np.sum(coef*np.abs(2*A*vals-A))
        actual=abs(2*A*x-A)
        assert abs(expect-actual)<=A/math.sqrt(n)+1e-11
        assert .5+1/(2*A)<=1
        counts['bernstein']+=1
# Huge-asymptotic logarithmic scales without representing N.  log(log(log N))=exp(M/c).
mp.mp.dps=80
c=1/(200*mp.log(6))
for M in range(1,201):
    L3=mp.exp(M/c); E=mp.mpf(6)**M
    # Compare log of the log(epsilon^-1), and log P, to logloglog N.
    loglog_eps_upper=mp.log(100*(M+1)*(E+1))+E*mp.log(2)+mp.log(mp.log(2*M)+1)
    logP_upper=M*M*mp.log(6)
    assert loglog_eps_upper<L3/100 and logP_upper<L3/100
    counts['scales']+=1
print(json.dumps({'status':'PASS','counts':counts},sort_keys=True))
