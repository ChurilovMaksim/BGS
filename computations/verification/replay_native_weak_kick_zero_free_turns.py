
#!/usr/bin/env python3
"""Uniform zero-free turn estimates and exact second and third jets."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from collections import Counter
from math import gcd,isqrt,factorial,comb


def pell(j):
    h,v=1,0
    for _ in range(j):
        h,v=h+2*v,h+v
    assert h*h-2*v*v==(-1)**j
    return h,v


def dim(j):
    h,v=pell(j)
    n=h if j%2 else v
    return n//(n&-n)


def rotate(w,j,N):
    x,y=w
    h,v=pell(j)
    a=h*h+2*v*v
    b=2*h*v
    return ((a*x+2*b*y)%N,(b*x+a*y)%N)


def mul(p,q):
    # Fourier product in exact Gaussian integers.
    out=Counter()
    for (a,b),(x,y) in p.items():
        for (c,d),(u,v) in q.items():
            w=a+c,b+d
            A,B=out.get(w,(0,0))
            out[w]=A+x*u-y*v,B+x*v+y*u
    return out


def symbol():
    # 2(1-cos7q) and 2(1+cos q), times additive box
    # 100 + 10 sin(q) + 10 cos(p-alpha), alpha from (-3+4i)/5.
    r4=mul({(0,0):(2,0),(0,7):(-1,0),(0,-7):(-1,0)},
           {(0,0):(2,0),(0,1):(1,0),(0,-1):(1,0)})
    raw=mul(r4,{(0,0):(100,0),(0,1):(0,-5),(0,-1):(0,5),
                (1,0):(-3,-4),(-1,0):(-3,4)})
    assert raw.pop((0,0))==(400,0)
    for k in (-7,7):
        a,b=raw[(0,k)]
        raw[(0,k)]=(a+2000,b)
    out={k:v for k,v in raw.items() if v!=(0,0)}
    assert len(out)==32
    assert sum(abs(a)+abs(b) for a,b in out.values())==4744
    for (x,y),(a,b) in out.items():
        assert out[-x,-y]==(a,-b)
    return out




def walk(w,d):
    u,v=w
    for _ in range(abs(d)):
        if d<0:u,v=3*u-4*v,3*v-2*u
        else:u,v=3*u+4*v,3*v+2*u
    return u,v


def check():
    a=Q(1,10**6)
    t=200*a
    # sum_{n>=2} n^3 t^n.
    A=253*(t*(1+4*t+t*t)/(1-t)**4-t)
    assert A<Q(1,10000) and 2*3066*A<1
    # e<11/4, 22 e^2 L <200.
    assert 22*Q(11,4)**2*Q(6,5)<200
    assert Q(28,48)*10+Q(28,24)*29<40
    assert 2*Q(22,7)*3*140<3000
    # Pair and triple arithmetic; ordered anchored times.
    A={w:(x*(-1)**((w[0]*w[1])%2),y*(-1)**((w[0]*w[1])%2))
       for w,(x,y) in symbol().items()}
    D={}
    second=(0,0)
    for j in range(-66,67):
        for w,(x,y) in A.items():
            u,v=walk(w,j)
            a,b=D.get((u,v),(0,0))
            D[u,v]=a+x,b+y
            a,b=A.get((-u,-v),(0,0))
            r,s=second
            second=r+a*x-b*y,s+a*y+b*x
    r=s=0
    for (u,v),(a,b) in A.items():
        for (x,y),(c,d) in D.items():
            q,g=D.get((-u-x,-v-y),(0,0))
            r+=(a*c-b*d)*q-(a*d+b*c)*g
            s+=(a*d+b*c)*q+(a*c-b*d)*g
    assert second[1]==s==0
    V=Q(second[0],4000**2)
    K=Q(r,4000**3)
    assert V==Q(1650797,4000000)
    assert K==-Q(141993,10**7)
    assert Q(1,5000)*2*10**18==4*10**14
    assert 4*Q(1,10**2)<V/2-Q(1,10)
    assert V/2+4*Q(1,10**2)<Q(3,10)
    print("sum bound, second, third",float(253*(t*(1+4*t+t*t)/(1-t)**4-t)),V,K)


if __name__=="__main__":
    check()
