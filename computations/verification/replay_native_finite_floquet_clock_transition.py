
#!/usr/bin/env python3
"""Exact Pell, moment and anti-concentration guards; no large matrices."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from collections import Counter
from math import gcd,isqrt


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


def canonical(w,N,R):
    # Group by S action; no assumption on smaller orbit lengths.
    first=(w[0]%N,w[1]%N)
    rep=first
    a,b=first
    for d in range(1,R+1):
        a,b=(3*a+4*b)%N,(2*a+3*b)%N
        if (a,b)==first:
            assert R%d==0
            return rep,d
        if (a,b)<rep:
            rep=a,b
    raise AssertionError


def lite(R):
    N=dim(R)
    assert N>10**40 and N%2==1
    assert rotate((1,0),R,N)==(1,0)
    rows={}
    for w,(x,y) in symbol().items():
        rep,d=canonical(w,N,R)
        assert d==R and rep!=(0,0)
        a,b=rows.get(rep,(0,0))
        rows[rep]=a+x,b+y
    assert len(rows)==30
    v=Q(sum(x*x+y*y for x,y in rows.values()),4000**2*R)
    assert v==Q(1650797,4000000*R)
    # Post-collision Fourier magnitudes rounded outwards.
    den=10**8
    masses={w:isqrt((x*x+y*y)*den*den)+1 for w,(x,y) in rows.items()}
    for x,y in masses:
        assert masses[canonical((-x,-y),N,R)[0]]==masses[x,y]
    # Divisor table for exact periods and self-antipodal classes.
    steps=[]
    for d in range(1,R):
        if R%d:continue
        a,b=rotate((1,0),d,N)
        steps.append((d,gcd(N,a-1,b),gcd(N,a+1,b)))
    peak=max(g1 for d,g1,g2 in steps)
    assert R*peak*10**17<N
    # Coarser than orbit grouping: norm and content only.
    small=Counter()
    for (x,y),c in masses.items():
        for (a,b),q in masses.items():
            for _ in range(R):
                u,vv=(x+a)%N,(y+b)%N
                g=gcd(N,u,vv)
                I=(u*u-2*vv*vv)%N
                small[I,g]+=c*q
                a,b=(3*a+4*b)%N,(2*a+3*b)%N
    assert sum(small.values())==R*sum(masses.values())**2
    sums={};denom={}
    for (I,g),t in small.items():
        if g not in denom:
            N1=N//g
            d=next((d for d,g1,g2 in steps if not g1%N1),R)
            selfsym=(g==N or any(not g2%N1 for k,g1,g2 in steps if k*2==d))
            denom[g]=d if selfsym else 2*d
        sums[denom[g]]=sums.get(denom[g],0)+t*t
    fourth=Q(sum(t*(2*R//z) for z,t in sums.items()),2*(4000*den)**4*R**3)
    third=Q(sum(small[(x*x-2*y*y)%N,gcd(N,x,y)]*c for (x,y),c in masses.items()),
            R**2*(4000*den)**3)
    assert fourth<Q(307,100)*v*v
    assert third*third<Q(11,1000)**2*v**3
    return N,v,fourth,third,peak,len(small)


def smallball(rad):
    return (1-Q(9998,10000)/Q(31,10))/(1-rad**2/Q(31,10))**2


def verify():
    # L=1.186 < 1.2; q-direction projection error e <= .4 R t.
    L=Q(6,5)
    assert Q(5,2)*L**2/107+L*Q(2,5)+3*L*Q(2,5)**2*Q(15,1000)<Q(53,100)
    # Normalized bare X moments and small-ball inequalities.
    assert (2*10**2)**4*Q(1,10**17)*4<Q(1,10**6)
    assert Q(3071,1000)+Q(24,1000)<Q(31,10)
    assert Q(6001,1000)+Q(24,1000)+Q(2,10000)<Q(62,10)
    assert 1+Q(2,10000)<Q(31,10)
    assert smallball(Q(16,100))<Q(69,100)
    assert smallball(Q(19,100))<Q(695,1000)
    for p,dx,c in [(Q(69,100),Q(3,10),1400),(Q(695,1000),Q(2,100),10**6)]:
        assert p**2+(1-p)**2+3/(dx*c)<Q(5799,10000)
    # Canonical weight inputs from the independent directed calculation.
    assert (Q(37,100)/(2*Q(44,100)))**2<Q(18,100)
    assert Q(18,100)/Q(609,10000)<3
    assert Q(58,100)*Q(61,1000)<Q(36,1000)
    assert Q(609,10000)-Q(14,10)*Q(11,1000)-Q(16,100)*Q(15,1000)/16>Q(45,1000)
    assert Q(45,1000)/Q(75,100000)==60
    # v=0.41269925/R, so sqrt(v)<1/16 for R>=107.
    assert Q(1650797,4000000*107)<Q(1,16**2)
    # For the remaining short transition the sinc loss uses difference moments.
    assert 1-Q(1,2)*(Q(1999,1000)/3-Q(122,10)/36)<Q(84,100)
    assert 1-Q(7,8)*(Q(1999,1000)/3-Q(122,10)/36)<Q(72,100)
    assert 4*31**3*Q(1,10**10)+Q(1,10**6)<Q(1,1000)
    assert 2*Q(3071,1000)+6*Q(10001,10000)**2+8*Q(1,10000)*Q(12,1000)<Q(122,10)
    assert 2*(Q(9999,10000)-Q(1,10000)**2)>Q(1999,1000)


def check(R):
    N,v,fourth,third,peak,num=lite(R)
    t=Q(N,10**80)
    c2=(N*t)**2*v
    rt=R*t
    assert rt<Q(15,1000) and rt**2*v<Q(75,100000)**2
    assert Q(53,100)**2*rt**2<Q(18,100)**2*v
    if R in (109,110,112):
        assert c2>16**2 and Q(53,100)**2*rt**2<Q(1,10**20)*v
    elif R==107:
        assert c2>1 and Q(53,100)**2*rt**2<Q(1,10**20)*v
    else:
        assert c2>1400**2
        assert Q(53,100)**2*rt**2<Q(1,100)**2*v or c2>10**12
    if R in (107,109,110,112):
        assert Q(6,5)**2<30**2*v
    return R,N,c2,rt**2*v,fourth/v**2,third**2/v**3,Q(R*peak,N),num


if __name__=="__main__":
    verify()
    rows=[check(R) for R in range(107,201) if R!=108]
    assert len(rows)==93 and len([r for r in rows if r[0]>=111 and r[0]!=112])==89
    print("period count",len(rows),"invariant classes",sum(row[-1] for row in rows))
    for idx in (1,2,3,4,5,6):
        R,N,*_=max(rows,key=lambda row:row[idx])
        print("max column",idx,"at R",R,"value",float(max(row[idx] for row in rows)))
