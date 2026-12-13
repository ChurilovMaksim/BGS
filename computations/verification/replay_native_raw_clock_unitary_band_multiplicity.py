#!/usr/bin/env python3
"""Integer and directed-rational checks for unitary strict-band ambiguity.

The small parameter is t=N*tau. The replay bounds the whole real
punctured interval for N=5 via Taylor/derivative margins. It does not
round exp(i*t*A) to the identity or assume floating eigensolver output.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as Q
from math import isqrt, comb


class I:
    def __init__(self,a,b=None):
        self.a,self.b = Q(a),Q(a if b is None else b)
        assert self.a <= self.b

    def __add__(self,y):
        y = real(y)
        return I(self.a+y.a,self.b+y.b)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.b,-self.a)

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,y):
        return (-self)+y

    def __mul__(self,y):
        y = real(y)
        v = [s*t for s in (self.a,self.b) for t in (y.a,y.b)]
        return I(min(v),max(v))

    __rmul__ = __mul__

    def __truediv__(self,y):
        y = real(y)
        assert y.a*y.b > 0
        return self*I(1/y.b,1/y.a)

    def inside(self,a,b):
        assert Q(a) < self.a and self.b < Q(b)


def real(x):
    return x if isinstance(x,I) else I(x)


class C:
    def __init__(self,x=0,y=0):
        self.x,self.y = real(x),real(y)

    def __add__(self,z):
        z = cp(z)
        return C(self.x+z.x,self.y+z.y)

    __radd__ = __add__

    def __neg__(self):
        return C(-self.x,-self.y)

    def __sub__(self,z):
        return self+(-z)

    def __rsub__(self,z):
        return (-self)+z

    def __mul__(self,z):
        z = cp(z)
        return C(self.x*z.x-self.y*z.y,self.x*z.y+self.y*z.x)

    __rmul__ = __mul__

    def __truediv__(self,z):
        return C(self.x/z,self.y/z)

    def bar(self):
        return C(self.x,-self.y)

    def norm(self):
        return self.x*self.x+self.y*self.y


def cp(z):
    return z if isinstance(z,C) else C(z)


def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def tr(a):
    return sum(a[j][j] for j in range(len(a)))



from itertools import combinations_with_replacement, permutations


def prime_orders():
    good = []
    tiny = []
    for p in range(5,102,4):
        if any(p%j==0 for j in range(2,isqrt(p)+1)):
            continue
        a,b,c,d = 1,0,0,1
        for k in range(1,2*p+1):
            a,b,c,d = (3*a+2*b)%p,(4*a+3*b)%p,(3*c+2*d)%p,(4*c+3*d)%p
            if (a,b,c,d)==(1,0,0,1):
                break
            assert ((a-1)*(d-1)-b*c)%p != 0
        if k==p+1:
            good.append(p)
            r = p+1
            t = Q(1,32*p**3*r)
            assert 5*p**2*r*t + 4*Q(22,7)*p**3*r*t < 1
        else:
            tiny.append((p,k))
    print("full orders:",good,"excluded:",tiny)
    assert good == [5,13,37,53,61,101]
    assert Q(5,32*5)+4*Q(22,7)/32 < 1
    assert 2*Q(6,5)**2 < 4 and 4*Q(6,5)<5


def sixth_roots():
    z = [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
    def k(xs,m):
        a = sum(z[(m*x)%6][0] for x in xs)
        b = sum(z[(m*x)%6][1] for x in xs)
        return a*a+a*b+b*b
    cases = passed = 0
    for xs in combinations_with_replacement(range(6),5):
        c = [xs.count(j) for j in range(6)]
        assert sum(k(xs,m) for m in range(6)) == 6*sum(v*v for v in c)
        ok = all(k(xs,m) == 1 for m in (7,8,9))
        assert ok == (len(set(xs))==5)
        cases += 1
        passed += ok
    assert (cases,passed)==(252,6)
    print("rounded sixth-root patterns:",cases,"accepted:",passed)


def jets():
    # Raw displacement variables u1,u2,v1,v2; ordered bare roots 1,...,5.
    sin3 = [0,Q(1,2),Q(1,2),0,-Q(1,2),-Q(1,2)]
    cos6 = [1,Q(1,2),-Q(1,2),-1,-Q(1,2),Q(1,2)]
    def jet(m,x):
        u,v,a,b = x
        shifts = (a+u,b+v,0,b-v,a-u)
        lin = quad = Q(0)
        for j,t in enumerate(shifts):
            for k,s in enumerate(shifts):
                h = m*(j-k)%6
                y = m*(t-s)
                lin -= sin3[h]*y
                quad -= Q(1,2)*cos6[h]*y*y
        return lin,quad
    count = 0
    for j in range(4):
        for k in range(j,4):
            y = [int(i==j)+int(i==k) for i in range(4)]
            u,v,a,b = y
            (f5,g5),(f6,g6),(f7,g7),(f8,g8),(f9,g9) = [jet(m,y) for m in range(5,10)]
            assert f6==f9==0 and f5/10==-f7/14
            assert (f7/14+f8/16)/2==u and (f7/14-f8/16)/2==v
            b6,b9 = -g6/72-5*(u*u+v*v),g9/162+u*u-v*v
            z1 = (b6-b9)/2
            z2 = (b6-Q(5,3)*z1)/3
            ell = (g5/5+g7/7)/24-2*u*u-3*u*v-v*v
            w = b-Q(2,3)*a
            assert z1==a*a and z2==w*w and ell==Q(1,3)*a*a-a*w
            count += 1
    print("quadratic checks on symmetric basis:",count)


def sqrtn(x):
    z = real(x)
    d = 10**52
    def lower(y):
        return isqrt(y.numerator*d*d//y.denominator)
    a,b = Q(lower(z.a),d),Q(lower(z.b)+1,d)
    assert a*a<=z.a and z.b<b*b
    return I(a,b)


def powers(m,n):
    out = [[[C(int(i==j)) for j in range(5)] for i in range(5)]]
    for _ in range(n):
        out.append(mm(out[-1],m))
    return out


def det(a):
    n = len(a)
    total = I(0)
    for perm in permutations(range(n)):
        x = I((-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n)))
        for i,j in enumerate(perm):
            x = x*a[i][j]
        total = total+x
    return total


def native():
    # Raw modular half at +1 is +3 in F_5, never the real midpoint.
    s = sqrtn(5)
    zeta = C(s-1,sqrtn(10+2*s))/4
    omega = C(1,sqrtn(3))/2
    def roots(z,n):
        out = [C(1)]
        for j in range(1,n):
            out.append(out[-1]*z)
        return out
    w,v = roots(zeta,5),roots(omega,6)
    def r(j):
        return (1-w[7*j%5].x)*(1+w[j%5].x)
    a = [[C() for _ in range(5)] for _ in range(5)]
    for i in range(5):
        a[i][i] = C(w[7*i%5].x+r(i)/10+r(i)*w[i].y/100-Q(1,10))
        a[i][(i+1)%5] = C(-3,-4)*r(i+3)/1000
        a[(i+1)%5][i] = a[i][(i+1)%5].bar()
    m = [[w[(-pow(8,-1,5)*(3*i*i-2*i*j+3*j*j))%5]/s
          for j in range(5)] for i in range(5)]
    aa,mm0 = powers(a,4),powers(m,5)
    ta = [tr(x) for x in aa]
    tm = [tr(x) for x in mm0]
    for x in tm[1:]:
        (x.x+1).inside('-1e-40','1e-40')
        x.y.inside('-1e-40','1e-40')
    tr_am = [tr(mm(a,x)) for x in mm0]
    slopes = [sum(v[-i*j%6]*tr_am[i] for i in range(6))/6 for j in range(6)]
    for x in slopes:
        x.y.inside('-1e-40','1e-40')
    w1 = (slopes[1].x+slopes[5].x)/2-slopes[3].x
    w2 = (slopes[2].x+slopes[4].x)/2-slopes[3].x-2*w1/3
    w1.inside('.513177600836','.513177600837')
    (w2+Q(3,8)).inside('-1e-40','1e-40')
    (-240*w1*w2).inside('46.1859840752','46.1859840753')
    d = []
    for h in (1,2):
        row = [C(0,h)*(tr(mm(aa[j],mm0[h]))-ta[j]*tm[h]/5)
               for j in range(1,5)]
        d.extend([[x.x for x in row],[x.y for x in row]])
    den = det(d)
    den.inside('5.18452e-14','5.18454e-14')
    col_norms = []
    for j in range(4):
        col = [det([[d[u][v] for v in range(4) if v!=j]
                    for u in range(4) if u!=i])/den for i in range(4)]
        col_norms.append(sum(max(abs(z.a),abs(z.b)) for z in col))
    assert Q('3.987e8')<max(col_norms)<Q('3.988e8')
    print("bare slopes: 0.513177600836... and -3/8 to 40 places")
    print("K5 split coefficient in (46.1859840752,46.1859840753)")
    print("native derivative determinant in (5.18452,5.18454) e-14, inverse norm <3.988e8")


def margins():
    t,pi = Q('1e-24'),Q(22,7)
    assert Q(5,3)*2*pi*5 < 60
    assert 120*t < Q('1e-10') and 54*Q('1e-10') < Q(1,2)
    assert 25*54**2 == 72900 and 25*54**3//3 == 1312200
    assert 72900**2 < (4000*14)**2*3
    err = Q(1312200)
    assert err/72+5*2*12000<140000
    assert err/162+2*12000<33000
    assert Q(140000+33000,2)<150000
    assert (140000+Q(5,3)*150000)/3<150000
    assert err*Q(1,70)+6*12000<150000
    eps = Q('3e-13')
    assert 4000*120**2*t<eps and 150000*120**3*t<eps
    assert 4*eps/60==Q('2e-14')
    assert Q(6,5)**2/2 + 4*Q(6,5)**2 + 2 < 10
    assert 2*eps/Q('.37') < Q('2e-12')
    assert 4*eps+Q('1e-8')*Q('1e-10') < Q('1e-10')
    assert 2*(2*Q('1e-10')+Q('2e-14')) < Q('1e-8')
    cost = 120*(2*eps+Q(8,3)*(Q('2e-12')+80*t))
    assert cost < Q('1e-9')
    assert Q('46.1859840752')-cost>Q('46.18598407')
    assert Q('46.1859840753')+cost<Q('46.18598408')
    assert 4*10*pi*5 < 630
    assert 8*Q(6,5)**4 < 17
    h = 4*10**8
    r = 6*10**11
    assert h*630 < r/2
    assert h*5*4*17**2*r*Q('1e-25') < Q('0.15')
    print("spectral and native contraction / splitting margins: PASS")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    prime_orders()
    sixth_roots()
    jets()
    native()
    margins()


if __name__=="__main__":
    main()
