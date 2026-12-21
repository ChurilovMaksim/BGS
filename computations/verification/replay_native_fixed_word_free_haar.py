"""Finite exact convention and derivative checks for BGS-TRACE-993.

The replay checks identities, not the limiting trace or freeness theorem.
Only Python's standard library is needed.
"""
import json
from fractions import Fraction as F
from itertools import product


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def addf(*series):
    out = {}
    for pol in series:
        for k, (a, b) in pol.items():
            x, y = out.get(k, (0, 0))
            out[k] = (x+a, y+b)
    return {k:v for k,v in out.items() if any(v)}


def mulf(a, b):
    return addf(*({(k+s,l+t):(x*u-y*v,x*v+y*u)}
                  for (k,l),(x,y) in a.items() for (s,t),(u,v) in b.items()))


def sf(a, q):
    return {k:(q*x,q*y) for k,(x,y) in a.items()}


def chart_guard():
    r = {(k,0):(F(x,4),0) for k,x in
         [(0,4),(1,2),(-1,2),(7,-2),(-7,-2),(6,-1),(-6,-1),(8,-1),(-8,-1)]}
    cos = {(7,0):(F(1,2),0),(-7,0):(F(1,2),0),(0,0):(F(-1,10),0)}
    sin = {(1,0):(0,F(-1,2)),(-1,0):(0,F(1,2))}
    phase = {(0,1):(F(-3,10),F(-2,5)),(0,-1):(F(-3,10),F(2,5))}
    shift = {k:(v[0]*(-1 if k[0]%2 else 1),0) for k,v in r.items()}
    plain = addf(cos, sf(r,F(1,10)), sf(mulf(r,sin),F(1,100)))
    raw = addf(plain,sf(mulf(r,phase),F(1,100)))
    ordinary = addf(plain,sf(mulf(shift,phase),F(1,100)))
    require(ordinary == {k:tuple(v*(-1 if k[0]*k[1]%2 else 1) for v in x)
                         for k,x in raw.items()}, "ordinary Weyl half-shift")
    require(len(raw)==32, "native support size")
    # Derivatives in angular units h=2*pi*q, t=2*pi*p at (0,0).
    def moment(a,b):
        rr=ii=0
        for (k,l),(u,v) in ordinary.items():
            f=k**a*l**b
            for _ in range((a+b)%4):
                u,v=-v,u
            rr+=f*u
            ii+=f*v
        return rr,ii
    require(moment(1,0)==moment(0,1)==(0,0), "critical origin")
    require(moment(2,0)==(F(-9803,250),0), "native Hessian")
    require(moment(1,1)==moment(0,2)==(0,0), "nilpotent Hessian shape")
    return len(raw), str(moment(2,0)[0])


I = (1,0,0,1)
S = (3,4,2,3)
SIN = (3,-4,-2,3)
L0 = (0,0,1,0)


def mm(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)


def power(n):
    u=I
    for _ in range(abs(n)):
        u=mm(u,S if n>=0 else SIN)
    return u


def trace(m):
    return m[0]+m[3]


def nil(j):
    return mm(power(-j),mm(L0,power(j)))


def leading_guard(blocks):
    # Reverse pullback convention does not affect nonvanishing.
    z=I
    want=1
    for (j,m),(k,_) in zip(blocks,blocks[1:]+blocks[:1]):
        z=mm(z,tuple(m*x for x in nil(j)))
        want*=m*power(j-k)[1]
    require(want!=0 and trace(z)==want, "cyclic rank-one trace product")


def cyclic(blocks):
    a=list(blocks)
    while len(a)>1 and a[0][0]==a[-1][0]:
        j,m=a.pop(0)
        _,n=a.pop()
        if m+n:
            a.insert(0,(j,m+n))
    return a


def words(n):
    level=[()]
    for _ in range(n):
        level=[w+(k,) for w in level for k in (-2,-1,1,2)
               if not w or w[-1]!=-k]
        yield from level


def main():
    ncoeff, hh=chart_guard()
    for j in range(-10,11):
        u=nil(j)
        require(u!=(0,0,0,0) and mm(u,u)==(0,0,0,0), "nonzero shear")
    cyclic_tests=0
    for r in range(2,6):
        for js in product(range(-2,3),repeat=r):
            if all(js[i]!=js[(i+1)%r] for i in range(r)):
                b=tuple((j,(-2,1,3)[(i+j)%3]) for i,j in enumerate(js))
                leading_guard(b)
                cyclic_tests+=1
    reduced=nonzero=zero=0
    for w in words(7):
        reduced+=1
        e=sum(k for k in w if abs(k)==1)
        if e:
            nonzero+=1
            require(trace(power(e))>2, "nonzero carrier exponent")
            continue
        zero+=1
        j=0
        b=[]
        for k in w:
            if abs(k)==1:
                j+=k
            else:
                m=k//2
                if b and b[-1][0]==j:
                    old=b.pop()[1]
                    if old+m:
                        b.append((j,old+m))
                else:
                    b.append((j,m))
        b=tuple(cyclic(b))
        require(bool(b),"nonempty cyclic normal form")
        if len(b)>1:
            leading_guard(b)
        else:
            require(b[0][1]!=0,"nonzero shear exponent")
    print(json.dumps({"angular_hessian_hh":hh,"native_coefficients":ncoeff,
                      "cyclic_product_fixtures":cyclic_tests,
                      "reduced_word_fixtures":reduced,
                      "nonzero_carrier_fixtures":nonzero,
                      "zero_carrier_fixtures":zero},sort_keys=True))


if __name__=="__main__":
    main()
