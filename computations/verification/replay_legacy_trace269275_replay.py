if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import gcd
def pp(n):
    x,y=1,0
    for _ in range(n):x,y=x+2*y,x+y
    return x,y
h={m:pp(m)[0] for m in range(1,602,2)}
for m in h:
    assert h[m]%6 in (1,5)
    for n in h: assert gcd(h[m],h[n])==h[gcd(m,n)]
for m in range(1,201,2):assert h[3*m]==h[m]*(4*h[m]**2+3)
print('90601 exact gcd pairs and 100 triple identities PASS')
def isprime(q):return q>=2 and all(q%i for i in range(2,int(q**.5)+1))
def v(x,q):
    n=0
    while x%q==0:n+=1;x//=q
    return n
checks=0
for q in range(3,500,2):
    if not isprime(q):continue
    js=[m for m in h if h[m]%q==0]
    if not js:continue
    r=min(js)
    for m in h:
        assert (h[m]%q==0)==(m%r==0)
        if m%r==0:assert v(h[m],q)==v(h[r],q)+v(m//r,q)
        checks+=1
print('rank/LTE',checks,'checks PASS')
families=((2,8),(-2,8),(2,16),(-2,16))
def levels(nu,H):return [2*H//gcd(b*nu-a,2*H) for a,b in families]
assert levels(1,1)==[1]*4
for m in range(3,16,2):
    H=h[m]; prim=[0]*4
    for nu in range(1,2*H,2):
        if gcd(nu,H)>1:continue
        ds=levels(nu,H)
        assert sum(d*d<=H for d in ds)<=1
        for i,d in enumerate(ds):prim[i]+=d==1
    assert prim==[1]*4
print('m=1 counterexample and exact m=3..15 family test PASS')
# F3 complete scalar proof: h_m < (2.415)^m/2, lambda>5.
mu=F('1.9154712'); epshi=F('2.415'); A=F('3012.4')
m=15
B=(1-F(1,5**m))*(mu**m-A)/2
assert B>0 and B*B>2*m*epshi**m
assert mu**2/epshi * F(m,m+1)>1
# monotone lower proxy B_m^2/(2m epshi^m), actually increasing by > mu^2*m/(epshi*(m+1)).
print('all m>=15 inclusion bound via exact m15 and monotonic ratio PASS')
s=F('1.41421357'); assert s*s>2
for rate in [F('1.13287'), F('1.11238')*F('1.0184224')]:
    assert rate**3*(17+12*s)<mu**6
assert F('1.49')**3>epshi
# Actual L_m base lower >1.4923: use certified mu upper (or mu_lo) and xi_lo.
assert F('1.9154753')**2/F('2.4586893')>F('1.49')
assert h[167]>167**2 and h[167]>7
assert h[171]>171**2
print('M3 exact rate and h_p cutoff margin PASS')
# M5 actual real variables at genuine n_d=5 (q=7, q||h), d=7;
# Z=7, S=-1, X=2. choose x1=2,x2=-3, others 0.
d=7; z=7; xs=[2,-3,0,0,0]; S=sum(xs); X=-2*z*S//d
assert X==2 and sum(x*x for x in xs)==13>X and d<4*z*z/X
# relaxation minimum x_i=-Z/d, exact.
xs=[-F(z,d)]*5
assert 2*F(z,d)*sum(xs)+sum(x*x for x in xs)==-5*F(z,d)**2
print('M5 literal counterexample and sharp minimum PASS')
# uniform coefficient for the M3 comparison with the certified lower demand:
assert 2*167+1>3**5
assert F(4,5)*(1-F(1,5**495))**2*(1-A/mu**495)**2>F('0.79')
assert F('0.79')>F('0.99')*F('0.369')
print('M3 finite m>=495 prefactor exceeds max tabulated lower-demand prefactor PASS')
