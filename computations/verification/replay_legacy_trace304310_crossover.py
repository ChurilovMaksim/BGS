if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from math import isqrt
from sympy import isprime
# interval for ln x positive x by atanh series after dyadic scaling.
def logsmall(t):
    y=(t-1)/(t+1); assert 0<=y<=F(1,3)
    a=2*sum(y**(2*k+1)/F(2*k+1) for k in range(80))
    # positive geometric tail
    return a,a+2*y**161/(161*(1-y*y))
ln2=logsmall(F(2))
def log(x):
    n=0
    while x>=2:x/=2;n+=1
    while x<1:x*=2;n-=1
    l,h=logsmall(x)
    return l+n*(ln2[0] if n>=0 else ln2[1]), h+n*(ln2[1] if n>=0 else ln2[0])
D=10**18
s=isqrt(2*D*D)
epslo=1+F(s,D);epshi=1+F(s+1,D)
lne_lo=log(epslo)[0];lne_hi=log(epshi)[1]
lne_lo=F((lne_lo*D).numerator//(lne_lo*D).denominator,D); lne_hi=F(-(-(lne_hi*D).numerator//(lne_hi*D).denominator),D)
eglo=F('1.7810724');eghi=F('1.7810725')  # standard e^Euler constant enclosure
r=F('6.2339e-4')
def GL(p,d,upper=False):
    t=1-d+d*d/2-(0 if upper else d*d*d/6)
    b=(1+r)*t
    return (2*b**p-1)**2-1
# Strictly increasing envelope; upper eval use ln upper in e^γ·ln L,
# lower ln in reciprocal. For lower reverse.
def rob(p,upper=True):
    lo=log((2*p+1)*lne_lo)[0]; hi=log((2*p+1)*lne_hi)[1]
    return (eghi*hi+F('.6483')/lo-1 if upper else eglo*lo+F('.6483')/hi-1)
for ds,p in [('5.14476e-7',1386),('2.470e-6',1390),('5.0313e-6',1397),('3.4962e-4',3305),('1.1691e-4',1726),('7.4115e-6',1402),('7.1864e-6',1402)]:
    d=F(ds);m=GL(p,d)-rob(p)
    x=((1+r)*(1-d+d*d/2-d*d*d/6))**p
    b=(1+r)*(1-d+d*d/2-d*d*d/6);slope=4*x*(2*x-1)*(b-1)/b
    assert slope>2*eghi/(2*p+1)
    if m<=0: print("CHECK THRESHOLD",ds,p,float(m));p+=1;m=GL(p,d)-rob(p);assert m>0
    prev=GL(p-1,d,True)-rob(p-1,False)
    prime=p
    while not isprime(prime):prime+=1
    print(ds,p,'margin lower',float(m),'prior envelope margin upper',float(prev),'first prime by envelope',prime,flush=True)
