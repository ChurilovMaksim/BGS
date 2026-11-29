"""Exact rational arithmetic for the folded-return occupancy certificates."""
from fractions import Fraction as Q
from math import factorial


def check(p, msg):
    if not p:
        raise ValueError(msg)


def arctan(q, n):
    p=sum((-1)**j*q**(2*j+1)/(2*j+1) for j in range(n))
    nxt=p+(-1)**n*q**(2*n+1)/(2*n+1)
    return min(p,nxt), max(p,nxt)


def pi_bracket():
    lo1,hi1=arctan(Q(1,5),20)
    lo2,hi2=arctan(Q(1,239),8)
    a,b=16*lo1-4*hi2,16*hi1-4*lo2
    check(Q(3141592653589792,10**15)<a<b<Q(3141592653589794,10**15),
          "Machin pi bracket")
    return Q(3141592,10**6),Q(3141593,10**6)


def restricted(n,r,t):
    u,v=1,0
    for _ in range(r):
        u,v=u+2*v,u+v
    size=n*u
    check((Q(22,7)*t/size)**2/6<Q(1,10**8),"sinc error")


def rearrangement_lo(v,lo,hi,degree=8):
    p=1-v
    x,y=lo*p,hi*p
    # Upper alternating sine series; divide by pi after factoring out p.
    return p*sum((-1)**(j+1)*(x if j%2 else y)**(2*j)/factorial(2*j+1)
                 for j in range(1,degree//2+1))


def main():
    lo,hi=pi_bracket()
    table=[
        ("literal 2u205",2,205,410,Q(564,1000),Q(5235,10000)),
        ("transformed 2u205",2,205,410,Q(2746,10000),Q(7120,10000)),
        ("literal 2u203",2,203,406,Q(161,1000),Q(79969,100000)),
        ("transformed 7u205",7,205,615,Q(442,1000),Q(5994,10000)),
    ]
    error=Q(1,10**8)
    for desc,n,r,t,d,v in table:
        restricted(n,r,t)
        margin=rearrangement_lo(v,lo,hi)-d*d/2-error
        check(margin>0,desc)
        print(f"{desc}: bound {float(v):.7f}, exact margin rounded {float(margin):.7g}")


if __name__=="__main__":
    main()
