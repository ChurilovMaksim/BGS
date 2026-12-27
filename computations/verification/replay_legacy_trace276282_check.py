if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import log10
# Bounds from independent exact OP recert; choose slightly outward rational.
rows=[('8V','162.825','1.742426e14'),('8E','148.418','7.234012e11'),('16V','8284.875','2.543039e14'),('16E','7101.908','3.105701e13')]
es=[]
for name,v,a in rows:
    e=F(v)/(3*F(a));es.append(e)
    print(name,'eps lower',float(e),'log10',log10(float(e)))
    # 10^-113.80 lower than eps^9/17.31; compare fifth powers
    assert (e**9/F('17.31'))**5 > F(1,10**569)
    # 10^-25.62 lower than (eps/2)^2
    assert ((e/2)**2)**50 > F(1,10**1281)
assert min(es)>F('3e-13')
# J3 constant: 4*3^(4/3) < 17.307; (q/(q-1))^(2/3) <= 1+1e-50.
assert F('17.307')**3 > 4**3*3**4
# cW > 2.3e-26, tau >= 1e45 and q >= cW tau^2/9 => q > 2e63.
assert F('2.3e-26')**50 < F(1,10**1281)
assert F('17.307')*(1+F('1e-50')) + F(27)*F('1.001')/F('2.3e-26')*F('1e-30')+F('12e-30') < F('17.31')
# Cochrane-Pinner exact lambda upper
assert F('1.519672')**4 > F(16,3)
# Middle branch tau>=1e264: tau>=27 eps^-4 and lambda tau^-1/8<=eps.
assert F(10**264) > 27/min(es)**4
assert F('1.519672')**8 < min(es)**8*10**264
# Upper branch uses c_N<1 and q<p^(7/3), lambda p^-1/12 < eps.
assert F('1.519672')**12 < min(es)**12*10**264
assert 3**9 < 10**(264*2)
# p bound 10^(3*(113.80-25.62)) = 10^264.54; 264.5 safe weaker lower, not equality.
# Exact Pell arithmetic and selected finite subgroup energies.
def epspow(m):
    a,b=1,0
    for _ in range(m): a,b=a+2*b,a+b
    return a,b
def isprime(n):
    return n>=2 and all(n%d for d in range(2,int(n**.5)+1))
def subs(q):
    result=set()
    for g in range(2,q):
        H={1};u=g
        while u!=1: H.add(u);u=u*g%q
        if 3<=len(H)<=67 and len(H)%2: result.add(tuple(sorted(H)))
    return result
def energy(H,q,k):
    inv={u:pow(u,-1,q) for u in H}
    d=Counter((sum(t)%q,sum(inv[u] for u in t)%q) for t in product(H,repeat=k))
    return sum(x*x for x in d.values())
for p in range(5,174,2):
    if not isprime(p):continue
    h,b=epspow(p)
    a2,b2=epspow(2*p)
    assert (a2,b2)==(1+2*h*h,2*h*b)
h,_=epspow(33); assert h%23==0
print('p=11 q=23 counter to 3p<q:',h)
checks=0
for q in range(3,150):
    if not isprime(q):continue
    for H in subs(q):
        t=len(H);J2=energy(H,q,2);J3=energy(H,q,3)
        assert J2==2*t*t-t
        # Check degenerate triple bound without floating point.
        bad=0
        for a,b,c in product(H,repeat=3):
            x=(a-b-c)%q;y=(pow(a,-1,q)-pow(b,-1,q)-pow(c,-1,q))%q
            if x*y*(x*y-1)%q==0:bad+=1
        assert bad<=4*t*t
        checks+=1
print('exact subgroup checks',checks)

h,_=epspow(537); assert h%359==0 and isprime(359) and 359<537
print("p=179 q=359 confirmed, m=537")
