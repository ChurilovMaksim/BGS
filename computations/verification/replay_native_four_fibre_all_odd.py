#!/usr/bin/env python3
"""Rigorous interval checks for the all-odd four-colour generator width.
Uses exact integer arithmetic, trigonometric enclosures and one-sided LDL
brackets. No eigensolver or input from a numerical eigenvalue table.
"""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from math import factorial, gcd
from hashlib import sha256
import json

S=10**16
BOUNDARY=1040
UERR=S//10**10
P=Q(31415926535897932384626,10**22)


def arctan(q,n=25):
    a=sum(Q((-1)**i,(2*i+1)*q**(2*i+1)) for i in range(n))
    b=a+Q((-1)**n,(2*n+1)*q**(2*n+1))
    return min(a,b),max(a,b)


def symbol_audit():
    entries={}
    def add(k,l,a,b=0):
        c,d=entries.get((k,l),(Q(0),Q(0)))
        entries[k,l]=c+a,d+b
    add(0,0,-Q(1,10))
    for sign in (-1,1):
        add(7*sign,0,Q(1,2))
    r={0:Q(1)}
    for sign in (-1,1):
        r[sign]=Q(1,2)
        r[7*sign]=Q(-1,2)
        r[6*sign]=r[8*sign]=Q(-1,4)
    for k,v in r.items():
        add(k,0,v/10)
        for h in (-1,1):
            add(k+h,0,0,-h*v/200)
            add(k,h,-3*v/1000,-4*h*v/1000)
    entries={k:v for k,v in entries.items() if v!=(0,0)}
    assert entries.get((0,0)) is None
    assert max(abs(k)+abs(l) for k,l in entries)==9
    for (k,l),(a,b) in entries.items():
        assert entries[-k,-l]==(a,-b)
    cap=sum(abs(a)+abs(b) for a,b in entries.values())
    assert cap==Q(593,500)
    return {"modes":len(entries),"l1_cap":str(cap),"max_shift":9}


def valuation_audit(n):
    # Abstract place checks: the reduced odd order excludes -1, while
    # r on the shifted path has valuation 2*v(z-1).
    s=(n+1)//2
    assert (2*s)%n==1
    assert n%2==1 and (-1)**(n-1)==1
    assert (-3-4*2)%5!=0 and (1+2*2)%5==0
    assert (1**2-2**2,2*1*2)==(-3,4)
    def rvalue(order):
        if order%5:
            return Q(0)
        t=order
        while t%5==0:
            t//=5
        assert t%2==1
        return Q(5,2*order) if t==1 else Q(0)
    old=Q(0)
    total=0
    for j in range(n-1):
        k=(2*s+j)%n
        assert k==j+1
        order=n//gcd(k,n)
        assert order>1
        v=rvalue(order)
        assert 0<=v<=Q(1,2)
        new=old+Q(3,4)-v
        assert new>=old+Q(1,4)
        assert -Q(3,4)+v+new-old==0
        assert -Q(3,4)+2+v+old-new>=Q(1,2)
        old=new
        total+=int(v>0)
    assert (2*s+n-1)%n==0 and old>0
    return total


def checks():
    a,b=arctan(5)
    c,d=arctan(239)
    assert Q(314,100)<P<16*a-4*d<16*b-4*c<P+Q(1,10**22)<Q(22,7)
    assert 2*Q(22,7)/3<Q(21,10)
    assert Q(1,10**22)+Q(21,10)**35/factorial(35)<Q(1,S)
    assert 3*6*BOUNDARY<S
    assert 4*6*BOUNDARY+3<UERR
    # Analytic branch N>=1040.
    n=BOUNDARY
    pi0=Q(314,100)
    pi1=Q(22,7)
    assert 7*pi1/n<Q(1,40)
    assert Q(96,100)*(7*pi0)**2*(Q(1,2)-Q(1,40)**2/24)>220
    assert Q(9,100)*2*Q(2,49)-Q(2,100)*(7*pi1)**2/(2*n*n)>Q(220,n*n)
    assert Q(9,10)*(14*pi1)**2/(2*n*n)<Q(1,1000)
    assert (2*14*pi1)**2/(2*n*n)<Q(4,1000)
    assert Q(6,7)-Q(4,n)>Q(5,6)
    assert Q(899,1000)+Q(8,5)*Q(1996,1000)*Q(18,10)/200>Q(927,1000)
    assert (14*pi1)**2+2*100*pi1**2<4000
    assert Q(10,n*n)<Q(1,1000)
    assert 9*Q(1,40)+Q(14,n)<Q(1,4)
    assert Q(2*927+199,2001)>(Q(5,4)+Q(4,5))/2
    assert Q(16)*Q(4,5)**52*Q((40*27)**2)<200
    assert Q(4,5)**2*Q(28,27)**2<1


def floorq(z):
    return z.numerator//z.denominator


def phases(n):
    # Horner form of degree 34 Taylor polynomials, with Machin pi.
    x=2*P/n
    v=-x*x
    c=s=Q(0)
    for k in range(17,-1,-1):
        c=c*v+Q(1,factorial(2*k))
    for k in range(16,-1,-1):
        s=s*v+Q(1,factorial(2*k+1))
    a,b=floorq(S*c),floorq(S*x*s)
    roots=[]
    u,v=S,0
    for _ in range(n):
        roots.append((u,v))
        u,v=(a*u-b*v)//S,(b*u+a*v)//S
    assert (u-S)**2+v*v<=(6*n)**2
    return roots


def path(n,h,roots):
    # h=1 is raw q, h=-1 is q+1/2. Position indices start just
    # after the common zero bond. Phases of the other bonds are gauged out.
    start=(n+1)//2
    diag=[]
    bonds=[]
    for i in range(n):
        j=(start+i)%n
        x,y=roots[j]
        c=h*x
        t=h*y
        u=h*roots[(7*j)%n][0]
        diag.append(u-S//10+(S-u)*(S+c)*(10*S+t)//(100*S*S))
        k=(j+start)%n
        a=h*roots[(7*k)%n][0]
        b=h*roots[k][0]
        bonds.append((S-a)*(S+b)//(200*S))
    assert bonds[-1]==0
    return diag,[b*b for b in bonds[:-1]]


def top(diag,squares):
    # A pass at x certifies lambda_max<x. A failure certifies
    # lambda_max >= x-1, since p_exact(x-1)<=p_down(x).
    low=-2*S
    high=2*S
    while high-low>10**8:
        x=(high+low)//2
        p=x-diag[0]
        for j,t in enumerate(squares,1):
            if p<=0:
                break
            p=x-diag[j]+((-t)//p)
        if p>0:
            high=x
        else:
            low=x-1
    return low-UERR,high+UERR


def scan():
    digest=sha256()
    least=None
    n0=None
    count=0
    valued=0
    for n in range(3,BOUNDARY,2):
        valued+=valuation_audit(n)
        roots=phases(n)
        d0,t0=path(n,1,roots)
        d1,t1=path(n,-1,roots)
        a=top(d0,t0)[1]
        b=top([-x for x in d0],t0)[1]
        c=top(d1,t1)[0]
        # lambda_min(A_10)<=-1.1 exactly, by site zero.
        margin=n*n*(c+11*S//10-a-b)
        assert margin>S
        if least is None or margin<least:
            least=margin
            n0=n
        digest.update(f"{n},{a},{b},{c},{margin}\n".encode("ascii"))
        count+=1
    return {"symbol":symbol_audit(),"bonds":count*(count+1),
            "positive_valuation_bonds":valued,"odd_sizes":count,"first":3,"last":BOUNDARY-1,
            "weakest_dimension":n0,"scaled_width_gain_lower":str(Q(least,S)),
            "bracket_sha256":digest.hexdigest()}


def main():
    checks()
    print(json.dumps(scan(),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
