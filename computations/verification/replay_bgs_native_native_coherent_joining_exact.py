"""Finite cyclotomic packet convolution and exact Planck-tail estimate."""
from fractions import Fraction as F
from itertools import product


def need(x):
    if not x:
        raise ArithmeticError("coherent joining packet control")


def coeff(p,terms):
    out=[0]*p
    for a,b in terms:
        out[a%p]+=b
    return out


def modphi(x):
    return tuple(a-x[-1] for a in x[:-1])


def sq(x):
    p=len(x)
    return coeff(p,((a-b,x[a]*x[b]) for a,b in product(range(p),repeat=2)))


def cv(x,y):
    p=len(x)
    return coeff(p,((a+b,x[a]*y[b]) for a,b in product(range(p),repeat=2)))


def add(*xs):
    return [sum(c) for c in zip(*xs)]


def packet_test(p):
    chi=[max(0,3-min(k,p-k)) for k in range(p)]
    R=sum(t*t for t in chi)
    G=list(product(range(p),repeat=2))
    perm=[(2*j+1)%p for j in range(p)]
    phi=[j*j%p for j in range(p)]

    def ph(x):
        a,b=x
        return sq(coeff(p,((-b*j,chi[(j-a)%p]*chi[j]) for j in range(p))))

    def ip(x,y):
        a,b=x
        e,f=y
        return sq(coeff(p,((phi[j]+b*j-f*perm[j],chi[(j-a)%p]*chi[(perm[j]-e)%p])
                           for j in range(p))))

    rho={x:ph(x) for x in G}
    A={(u,v):sq(coeff(p,((phi[j]-v*j,1) for j in range(p) if (perm[j]-j)%p==u))) for u,v in G}
    need(modphi(add(*A.values()))==modphi([p*p]+[0]*(p-1)))
    need(modphi(add(*rho.values()))==modphi([p*R*R]+[0]*(p-1)))
    for a,b in G:
        left=add(*(ip((x,y),((x+a)%p,(y+b)%p)) for x,y in G))
        right=add(*(cv(A[u,v],rho[(a-u)%p,(b-v)%p]) for u,v in G))
        need(modphi(left)==modphi(right))
    for x in G:
        need(modphi(add(*(ip(x,y) for y in G)))==modphi([p*R*R]+[0]*(p-1)))
        need(modphi(add(*(ip(y,x) for y in G)))==modphi([p*R*R]+[0]*(p-1)))
    g=sum(F((chi[(j+1)%p]*chi[(j+a+1)%p]-chi[j]*chi[(j+a)%p])**2,R*R)
          for a,j in G)
    d=sum(F((chi[(j+1)%p]-chi[j])**2,R) for j in range(p))
    need(g<=4*d)
    return len(G)


if __name__=="__main__":
    n=sum(packet_test(p) for p in (5,7,11))
    print(f"Coherent mesh marginals and Weyl-power displacement convolution: {n} exact cyclotomic sites")
    print("Two-index packet-gradient estimate: three exact rational checks")
