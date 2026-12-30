import random, fractions, mpmath as mp
from fractions import Fraction as F
rng=random.Random(30122026)
mp.mp.dps=80
count=0
for k in range(1,151):
    r=mp.mpf(k)/100
    for z in [r,-r]:
        e=mp.cot(z/2)/2-1/z+z/12
        assert abs(e)<=abs(z)**3/400
        count+=1
for k in range(1,151):
    t=mp.mpf(k)/1000
    v=6*(-mp.expm1(-t/6))
    assert abs(mp.sqrt(v)-mp.sqrt(t-t*t/12))<=t**mp.mpf('2.5')/100
    count+=1
orders=0
for n in [2,3,7,13,31]:
    for _ in range(40):
        x=sorted(rng.sample(range(-1000,1000),n)); y=sorted(rng.sample(range(-1000,1000),n))
        d=[F(a-b) for a,b in zip(x,y)]; mean=sum(d)/n
        for i,side in [(d.index(max(d)),1),(d.index(min(d)),-1)]:
            drift=sum(F(1,x[i]-x[j])-F(1,y[i]-y[j]) for j in range(n) if i!=j)/n-(d[i]-mean)/12
            assert side*drift<=0; orders+=1
print({'high_precision_taylor_cases':count,'exact_rational_extremum_cases':orders})
