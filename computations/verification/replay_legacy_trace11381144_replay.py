if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import factorial
from itertools import product
# Independent exact integral of squared tent and s² weighted integral, split at center.
def integ_poly(c,a,b):return sum(v*(b**(j+1)-a**(j+1))/(j+1) for j,v in enumerate(c))
def mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c
a,c,b=F(5,4),F(3,2),F(7,4)
w1=[F(400),F(-640),F(256)]; w2=[F(784),F(-896),F(256)]
assert integ_poly(w1,a,c)+integ_poly(w2,c,b)==F(8,3)
assert (integ_poly([0,0]+w1,a,c)+integ_poly([0,0]+w2,c,b))/2==F(361,120)
# Verify the sharpened void contradiction with independent rational guards.
P=202; s=F(18,10**7); L=F(13,2); B=4610
Rhi=1-F(1,100)+F(1,20000)
assert (1+Rhi)/(1-Rhi)<P
assert 4*P**2*(100+2*P*s*(P-1)**2)<B**2
assert B*s/600<F(1,70000)
assert F(8,3)**23>1+70000**2
assert sum(F(7,5)**k/factorial(k) for k in range(6))>4
assert 2*F(1,100)*F(7,5)/F(314,100)**2<F(3,1000)
assert F(3,1000)+(6*P+3*B)*L*s+F(2,3)*25/70000<6*F(30028,1000000)
# Exact Blaschke linear coefficient for unit real eigenvalues ±1, repeated allowed.
cnt=0
for N in range(1,10):
    for l in range(N+1):
        signs=[1]*l+[-1]*(N-l)
        for r in (F(1,3),F(1,2),F(5,7),F(9,10)):
            num=[F(1)]; den=[F(1)]
            for sign in signs:
                num=mul(num,[-r*sign,1]);den=mul(den,[1,-r*sign])
            B0=num[0]; B1=num[1]-num[0]*den[1]
            q1=F(sum(signs),N); R2=r**(2*N)
            assert B1/B0==N*(r-1/r)*q1
            assert (1-R2)*r*q1+B0*B1==r*(1-R2-R2*N*(r**-2-1))*q1
            cnt+=1
print("Blaschke rational coefficients",cnt)
# Dyadic / loop exponents with rational bounds, no floating assumptions.
assert 6**7<25**4
assert F(1,5)**4*6**3<1
assert F(6,5)**1>1
assert 6<25 # (6^1/4)/(5^1/2)<1
assert F(13,10)*F(7,4)-1==F(51,40)
assert F(29,20)*F(3,4)==F(87,80)
assert F(11,10)*F(99,100)==F(1089,1000)
assert sum(F(7,5)**k/factorial(k) for k in range(6))>3 # log3<7/5 => /16<7/80
# Bare periods and nonzero cross-duration shift, all valid odd short durations.
cnt=0
for m in range(31,250,2):
    rs=list(range(3,m//5,2))
    for r in rs:
        d=(m-r)//2
        for rp in rs:
            if r==rp:continue
            dp=(m-rp)//2
            assert dp%d!=0 and (dp-r)%d!=0
            cnt+=1
print("cross-duration shifts",cnt)
# Endpoint digit criterion for L=[[5,2],[2,1]] norm∞7 or transpose/sign symmetries.
cnt=0
for a,b,c,d in product(range(-8,8),repeat=4):
    x,y,u,v=map(lambda z:F(z,16),(a,b,c,d)); dx=u-5*x-2*y;dy=v-2*x-y
    if dx.denominator==dy.denominator==1 and (dx or dy):
        assert max(abs(x),abs(y),abs(u),abs(v))>=F(1,8)
        cnt+=1
print("nonzero integer digits",cnt)
print("strict rational constants and exponent guards verified")
