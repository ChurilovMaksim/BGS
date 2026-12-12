#!/usr/bin/env python3
"""Exact arithmetic checks for the raw clock Gram proof.
All calculations are rational or integer, without constructing a huge quantum
matrix. The analytic pressure bound and Weyl identities are separate inputs.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from math import gcd,isqrt


tau=Q(1,10**80)


def powers(max_j):
    # S^j=[[a,2b],[b,a]], det 1.
    a,b=1,0
    for _ in range(max_j+1):
        assert a*a-2*b*b==1
        yield a,b
        a,b=3*a+4*b,2*a+3*b


def gram():
    # r=exp(-P)<.415 since P>.88.
    z=Q(88,100); v=t=1
    for j in range(1,8):
        t*=z/j
        v+=t
    r=Q(415,1000)
    assert r*v>1
    assert r/(1-r)<Q(72,100)
    assert 2*r/(1-r)**2<Q(25,10)
    s=Q(8,10)
    assert Q(72,100)*Q(11,10)<s
    assert Q(25,10)*Q(11,10)<3
    assert 3+3*s/(1-s)==15
    assert 15**2*(1+s)==405
    assert (1+s)/(3*(1-s))==3
    assert 12*Q(22,7)**2 < 11**2
    assert 3*Q(22,7)<11


def exact_prefix():
    N=10**60+7
    q=156
    S=list(powers(q+1))
    # H/2-10^-59 < P <= H/2, T_j=2a_j=lambda^j+lambda^-j.
    assert 2*S[q][0]<N*N
    assert (2*S[q+1][0]-1)*(1-Q(2*(q+1),10**59))>N*N
    for a,b in S[1:q]:
        assert gcd(2*a-2,N)==1
    tmax=Q(1,N)+2*q*N*tau
    assert tmax<Q(4,10**18)
    s=q*tmax
    W=q*s
    assert s<Q(8,10) and W<3
    assert (W/(1-s))**2*(1+s)/q**3+Q(11*q,N)<Q(1,10**29)
    # Reserve for exact moment adjustment. H=N, |start|<=N^2.
    n=N-q*((N-(N+10**6-1)//10**6)//q)
    assert Q(1,10**6)<=Q(n,N)<Q(101,10**8)
    assert (N-n)%q==0 and n>4*q
    # sqrt(q)<13; mean shift scaled by the harmonic index.
    err=13*(1+2*N*N*tau)/n
    assert err<Q(3,10**13)
    assert 8*q*q*13*err<Q(1,10**6)
    assert 4*q*13*err<Q(1,10**8)
    # Generic arbitrarily small regular-level perturbations are harmless.
    assert (Q(1,q)-Q(1,N))*(1-Q(2*n,N)-Q(1,N))**2>Q(99999,100000*q)
    # Separation >=6/N in radians. F_{2N} row sum bounded using zeta(2).
    assert Q(4,3)*(2+Q(22,7)**4/216)<4
    return N,q,n


def raw_symbol():
    # r4[k] is 4 times the coefficient of r; output 4000*c_{k,l}.
    r4={0:4,1:2,-1:2,7:-2,-7:-2,6:-1,-6:-1,8:-1,-8:-1}
    out={}
    for k in range(-9,10):
        c=r4.get(k,0)
        x=2000*(abs(k)==7)+100*c-400*(k==0)
        y=5*(r4.get(k+1,0)-r4.get(k-1,0))
        if x or y:
            out[(0,k)]=(x,y)
        if c:
            for a in (-1,1):
                out[(a,k)]=(-3*c,-4*a*c)
    assert len(out)==32
    assert sum(abs(x)+abs(y) for x,y in out.values())==4744
    return out


def real_return(period):
    S=list(powers(period))
    a,b=S[-1]
    N=gcd(a-1,b)
    while N%2==0:
        N//=2
    assert N>10**30
    peak=0
    for a,b in S[1:-1]:
        d1=gcd(a-1,b)
        d2=(2*a-2)//d1
        assert d2%d1==0
        peak=max(peak,gcd(N,d1)*gcd(N,d2))
    # Assemble B=sum_{j=0}^{period-1} M^j A M^{-j}.
    c={}
    for (x,y),(u,v) in raw_symbol().items():
        for j in range(period):
            a,b=c.get((x%N,y%N),(0,0))
            c[(x%N,y%N)]=(a+u,b+v)
            x,y=(3*x+4*y)%N,(2*x+3*y)%N
    sig=Q(sum(u*u+v*v for u,v in c.values()),period*4000**2)
    assert sig==Q(1650797,4000000)
    assert c.get((0,0),(0,0))==(0,0)
    return N,period,sig,Q(isqrt(peak)+1,N)


def moment4(N,r):
    symb=raw_symbol()
    maxe=0
    pairs=0
    for (a,b),c in symb.items():
        if a<0 or a==0 and b<0:continue
        pairs+=1
        assert symb[(-a,-b)]==(c[0],-c[1])
        row=[]
        for i in range(r):
            row.append((a%N,b%N));row.append((-a%N,-b%N))
            a,b=(3*a+4*b)%N,(2*a+3*b)%N
        weights={}
        for u,v in row:
            for w,x in row:
                index=((u+w)%N,(v+x)%N)
                weights[index]=weights.get(index,0)+1
        e=sum(t*t for t in weights.values())
        maxe=max(maxe,e)
    assert pairs==16 and maxe==12*r*r-6*r
    return Q(maxe,16*r**4)*Q(593,500)**4

def pinned_band(r):
    N,r,sig,gamma=real_return(r)
    tr4=moment4(N,r)
    t=N*tau
    beta=N*t
    L=Q(593,500)
    assert 2*beta*L<10
    D=8*N*r*t*t+4*r*t
    assert D+gamma*3**10<Q(1,10**15)
    error=2*r*D+r*(gamma*3**10)**2+Q(r,N)*(4*beta+2)
    assert error<Q(1,10**20)
    v=sig/r
    c2=beta**2*v
    assert 4*c2<1
    lower=1-Q(7,3)*c2+Q(31,15)*c2**2-Q(254,315)*c2**3-error
    upper=1-Q(7,3)*c2+Q(31,5)*beta**4*(2*tr4+6*v**2)/24+error
    assert lower<upper
    if r==105:
        assert N==7769927470067109254612252866121474934193
        assert 1-2*c2-D>Q(997,1000)
        assert lower>Q(9966616,10**7) and upper<Q(9966698,10**7)
    else:
        assert r==108 and N==19327204043555040941574116445308350591185
        assert 1-2*c2-D>Q(893,1000)
        assert lower>Q(8813410,10**7) and upper<Q(8927325,10**7)
    return N,r,12*r*r-6*r,float(error),float(lower),float(upper)


if __name__=="__main__":
    gram()
    print("literal-prefix guard N,q,n:",exact_prefix())
    for r in (105,108):
        print("literal band N,R,Emax,err,lower,upper:",pinned_band(r))
