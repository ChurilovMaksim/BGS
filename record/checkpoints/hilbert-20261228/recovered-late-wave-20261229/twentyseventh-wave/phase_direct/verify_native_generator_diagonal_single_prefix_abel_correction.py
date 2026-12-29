"""Finite Fejer prefix/shift and explicit separated-band countermodel controls.
No numerical claim about the infinite literal tower.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; do not use -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
from random import Random
rng=Random(20430)
# Exact small spectra on the fourth roots, with nonuniform generator-state
# spectral probabilities. Sum of row squares yields an even nonnegative
# positive-definite Fourier list c(n); identities do not need simplicity.
roots=((1,0),(0,1),(-1,0),(0,-1))
shifted=prefix=abel=spectral=0
for trial in range(8):
    rows=[]
    for i in range(4+trial):
        v=[rng.randrange(0,7) for _ in range(4)]
        if sum(v)==0:v[0]=1
        rows.append([F(x,sum(v)) for x in v])
    mass=[sum((p[l]*p[k] for p in rows for l in range(4) for k in range(4)
                   if (l-k)%4==j),F(0)) for j in range(4)]
    def ccalc(n):
        reim=[(sum((p[k]*roots[k*n%4][0] for k in range(4)),F(0)),
                sum((p[k]*roots[k*n%4][1] for k in range(4)),F(0))) for p in rows]
        return sum((x*x+y*y for x,y in reim),F(0))
    cs=[ccalc(n) for n in range(4)]
    c=lambda n: cs[n%4]
    for n in range(-9,10):
        assert c(n)==sum(mass[j]*roots[n*j%4][0] for j in range(4))
        assert not sum(mass[j]*roots[n*j%4][1] for j in range(4))
        assert c(n)>=0 and c(-n)==c(n);spectral+=1
    for H in range(1,11):
        t=lambda i: max(F(0),1-F(abs(i),H))
        A=c(0)+2*sum(c(i) for i in range(1,H))
        old=sum(t(i)*c(i) for i in range(1-H,H))
        assert old<=A
        for start in range(-17,18):
            j=start+H//2
            mid=sum(t(i)*c(j+i) for i in range(1-H,H))
            now=sum(c(i) for i in range(start,start+H))
            assert 0<=mid<=old and now<=2*mid<=2*A;shifted+=1
            L=1+(trial+abs(start))%23
            assert sum(c(i) for i in range(start,start+L))<=2*A*((L+H-1)//H);prefix+=1
        for r in (F(1,4),F(11,13),F(251,257)):
            ab=c(0)+2*sum(r**i*c(i) for i in range(1,5))/(1-r**4)
            assert ab>=r**(H-1)*A and ab<=c(0)+4*A/(1-r**H);abel+=1
# Exact positive-density separated-band control: Fejer coefficients vanish
# on the entire remote interval while its initial budget diverges with d.
remote=0
for d in range(2,31):
    N=d*d
    c=lambda n:N*max(F(0),1-F(abs(n),d))
    assert all(c(i)==0 for i in range(N,2*N+1))
    assert c(0)+2*sum(c(i) for i in range(1,N))==N*d
    remote+=1
print("exact positive-definite intensity Fourier tests:",spectral)
print("exact all-shift triangle / arbitrary-length prefix / full Abel:",shifted,prefix,abel)
print("remote-band nonconverse Fejer densities:",remote)
print("PASS: one positive initial finite prefix controls all shifts and the Abel tail; no literal bound proved.")
