"""Finite exact Pell subgroup and norm-chirp character checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def need(x):
    if not x:
        raise ArithmeticError("coprime torsion ambiguity control")


def power(e,mod=None):
    def mul(a,b):
        x,y=a
        u,v=b
        t=(x*u+2*y*v,x*v+y*u)
        return tuple(v%mod for v in t) if mod else t
    a=(1,0)
    b=(3,2)
    while e:
        if e%2:
            a=mul(a,b)
        e//=2
        b=mul(b,b)
    return a


def multiply(a,b):
    x,y=a
    u,v=b
    return x*u+2*y*v,x*v+y*u


def divide(a,b):
    x,y=a
    u,v=b
    d=u*u-2*v*v
    z,w=x*u-2*y*v,y*u-x*v
    need(d!=0 and z%d==w%d==0)
    return z//d,w//d


def mobius(c):
    k=0
    d=2
    while d*d<=c:
        if c%d==0:
            c//=d
            if c%d==0:
                return 0
            k+=1
        d+=1
    return (-1)**(k+(c>1))


def centered_cyclo(a,c):
    prime=41
    d=prime**a*c
    up=(1,0)
    dn=(1,0)
    for ac in (a-1,a):
        for r in range(1,c+1):
            if c%r:
                continue
            mu=mobius(c//r)*(-1 if ac==a-1 else 1)
            if mu:
                x,y=power(prime**ac*r)
                if mu>0:
                    up=multiply(up,(x-1,y))
                else:
                    dn=multiply(dn,(x-1,y))
    q=sum(gcd(c,r)==1 for r in range(1,c+1))
    u,v=power(20*prime**(a-1)*q)
    z,w=multiply(divide(up,dn),(u,-v))
    need(w==0 and z>0 and gcd(z,82)==1)
    return z


def less(a,limit):
    x,y=a
    return x<=limit and 2*y*y<=(limit-x)**2


def cyclo_grid(N):
    choices={}
    for c in range(1,61):
        if 60%c or c==5:
            continue
        choices[c]=sum(gcd(c,r)==1 for r in range(1,c+1))
    palette={0:()}
    for c,w in choices.items():
        palette.update({j+w:cs+(c,) for j,cs in list(palette.items())})
    need(set(palette)==set(range(57)))
    lo,hi=0,2*N.bit_length()
    while lo+1<hi:
        mid=(lo+hi)//2
        if less(tuple(2*v for v in power(20*(mid+2))),N):
            lo=mid
        else:
            hi=mid
    M=1
    a=1
    while lo:
        serial=lo%41
        for c in palette[serial]:
            M*=centered_cyclo(a,c)
        lo//=41
        a+=1
    uu,vv=power(100)
    need(gcd(M,82)==1 and 2*M<=N)
    need(not less((2*M*uu,2*M*vv),N-1))
    m=60*(N//41)
    need(power(m,2*M)==(1,0))
    need(power(m//2,2*M)[1]==0)
    return a-1


def energy(x):
    q,p=x
    return q*q-2*p*p


def main():
    for k in (1,2):
        r=41**k
        a,b=power(r)
        need(a*a-2*b*b==1 and b%4==2)
        M=b//2
        need(gcd(M,82)==1)
        n=N=1
        N=41
        while N<2*M:
            n+=1
            N*=41
        need(2*M<=N<82*M and n-1>=k)
        m=60*41**(n-1)
        need(m%(2*r)==0 and F(5,4)<F(m,N)<F(7,4))
        need(power(m,2*M)==(1,0))
        need(power(m,N)==(1,0))
        need(power(m//2,2*M)[1]==0)
    digits=sum(cyclo_grid(41**n) for n in (100,1000,1200))
    need(digits>=4)
    checked=0
    for d in (2,4,6,8,16):
        for q,p in product(range(2*d),range(d)):
            e=energy((q,p))
            for u,v in ((2*d,0),(0,d)):
                need((energy((q+u,p+v))-e)%(4*d)==0)
            need(energy((3*q-4*p,-2*q+3*p))==e)
            for x,y in product(range(2*d),range(d)):
                need((energy((q+x,p+y))-e-energy((x,y))-2*(q*x-2*p*y))==0)
            # The quotient group has nondegenerate pairing against (1,0),(0,1).
            need((q%(2*d)==0 and (2*p)%(2*d)==0)==((q,p)==(0,0)))
            checked+=1
    print("Coprime Pell subgroups in two literal upper-clock tower dimensions: exact")
    print(f"All-dimension cyclotomic palette replay: three tower dimensions and {digits} digit levels")
    print(f"Flat invariant norm chirp and perfect quadratic polarization: {checked} finite labels")
if __name__=="__main__":
    main()
