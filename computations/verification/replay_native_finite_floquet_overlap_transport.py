
#!/usr/bin/env python3
"""Exact commutator transport and collision guards for periods 201 to 208."""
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



def comm(R,N):
    W=10**8
    mass={k:isqrt((x*x+y*y)*W*W)+1 for k,(x,y) in symbol().items()}
    den=(4000*W)**2*7*N
    flat=Counter();lin=Counter();inv=Counter()
    for (x,y),c in mass.items():
        for (a,b),q in mass.items():
            for j in range(1,R):
                a,b=(3*a+4*b)%N,(2*a+3*b)%N
                u,w=(x+a)%N,(y+b)%N
                d=(x*b-y*a)%N
                value=c*q*min(14*N,44*min(d,N-d))
                flat[u,w]+=value
                lin[u,w]+=value*abs(R-2*j)
                inv[(u*u-2*w*w)%N,gcd(N,u,w)]+=value
    f=Q(sum(z*z for z in flat.values()),den**2)
    l=Q(sum(z*z for z in lin.values()),4*den**2)
    i=Q(sum(z*z for z in inv.values()),den**2)
    return f,l,i
def samples(n,D):
    # Directed binary powering: (1-u/B)^B <= exp(-u) <= (1+u/B)^(-B).
    B=1<<80
    W=B*B
    row=[]
    for j in range(n):
        h=n*n-j*j
        u=n*n
        if u>=80*h:
            row.append(0)
            continue
        lo=W*(B*h-u)//(B*h)
        hi=(W*B*h+B*h+u-1)//(B*h+u)
        for _ in range(80):
            lo=(lo*lo)//W
            hi=(hi*hi+W-1)//W
        x=lo*D//W
        assert 0<=x<=D and x*W<=D*lo<=D*hi<=(x+2)*W
        row.append(x)
    return row[:0:-1]+row



def verify_weight():
    # Two-sided control of w(0), extending the canonical pair quadrature.
    n=1024
    D=1<<60
    a=samples(n,D)
    e=Q(4*40320*32**8,(6*n)**8)
    eI=2*e+Q(4,D)
    eF=18*e+Q(8,D)
    I=Q(sum(a),n*D)
    f=Q(sum(x*x for x in a),n*D*D)
    assert I-eI>Q(44,100)
    assert (f-eF)**2/(4*(I+eI)**4)>Q(11394,100000)
    assert (f+eF)**2/(4*(I-eI)**4)<Q(114,1000)
    # √(J0 J2)+J0/N < .026.
    assert Q(61,1000)*Q(11,1000)<(Q(26,1000)-Q(1,10**60))**2
    # w(x)>.1139 on [0,2/c] by Lip(w)<10, c>10^60.
    assert Q(11394,100000)-20*Q(1,10**60)>Q(1139,10000)


def root_up(x):
    D=10**15
    a=Q(isqrt((D*D*x).__floor__())+1,D)
    assert a*a>x
    return a


def verify(R):
    N,v,fourth,third,peak,num=lite(R)
    assert N>10**76
    f,l,i=comm(R,N)
    # R||[G,A]||_2 <= sqrt(l), R||[G,Q]||_2 <= sqrt(R*i/(16*sigma)).
    sigma=2 if R%2 else 1
    C=(root_up(l)+root_up(R*i/(16*sigma)))/2
    t=Q(N,10**80)
    H2=R*R*t*t*v
    c2=N*N*t*t*v
    eps2=C*C*t*t/(R*R*v)
    assert c2>10**120 and t*t*v<Q(1,200)**2
    if R==207:
        E0,H0,h,p=Q(45,1000),Q(794,1000),Q(4,10),Q(754,1000)
        goal=Q(72,100)
        loss=Q(22,1000)
    else:
        E0,H0,h,p=Q(1,100),Q(136,1000),Q(17,100),Q(6904,10000)
        goal=Q(58,100)
        loss=Q(55,100)
    assert eps2<E0*E0 and H2<H0*H0
    delta=Q(1,1000)
    assert p>(1-Q(9998,10000)/Q(31,10))/(1-(h+delta/2)**2/Q(31,10))**2
    A=E0**2/(Q(999,1000)*h)**2
    T=Q(3071,1000)/(Q(314,100)/H0-h-delta)**4
    cap=(1+Q(1,10**17))*(p*p+(1-p)**2+2*(p+3*T)*(A+T))+R*A*A+Q(20*R,10**60)/delta
    assert cap<goal
    lower=Q(314,100)*Q(1139,10000)/(4*H0*(1+Q(11,7)*E0))-Q(57,1000)-Q(26,1000)
    assert lower>loss
    exactlow=Q(314,100)*Q(1139,10000)/(4*root_up(H2)*(1+Q(11,7)*root_up(eps2)))-Q(83,1000)
    assert exactlow>loss
    return R,N,num,float(root_up(eps2)),float(cap),float(exactlow)


if __name__=="__main__":
    verify_weight()
    rows=[verify(R) for R in range(201,209)]
    for row in rows:print(row)
    print("invariant classes",sum(row[2] for row in rows))
