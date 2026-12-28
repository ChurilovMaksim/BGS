"""Exact finite checks for the general resonant Jacobi family, including composite alphabets."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import deque
from math import gcd,isqrt
from functools import cache


def divrem(a,b):
    q=0
    while a and a.bit_length()>=b.bit_length():
        d=a.bit_length()-b.bit_length();a^=b<<d;q^=1<<d
    return q,a


def pgcd(a,b):
    while b:a,b=b,divrem(a,b)[1]
    return a


@cache
def cyclo(n):
    v=(1<<n)^1
    for d in range(1,n):
        if n%d==0:v,r=divrem(v,cyclo(d));assert r==0
    return v


def check(L,h,B,C):
    n=L*h;v=pow(2,-1,n);p=4*n+1
    while any(p%i==0 for i in range(2,isqrt(p)+1)):p+=4*n
    r=next(k for k in range(2,p) if pow(k,n,p)==1 and
           all(pow(k,d,p)!=1 for d in range(1,n) if n%d==0))
    def E(k):return pow(r,k%n,p)
    def g(j):return (2-E(L*(j+v))-E(-L*(j+v)))%p
    c={-1:3,0:5,1:7}
    score=[g(j)*sum(w*E(nu*(j+v)) for nu,w in c.items())%p for j in range(n)]
    lanes=[nu for nu in c if (B*nu-C)%L!=0]
    assert len(lanes)>=2
    for nu in lanes:
        for j in range(n):
            got=sum(E(-s*h*(B*nu-C))*E(-s*h*C)*score[(j+s*B*h)%n] for s in range(L))
            assert got*pow(L,-1,p)%p==c[nu]*E(nu*(j+v))*g(j)%p
    e=lanes[-1]-lanes[0]
    assert e in (1,2) and gcd(e,n)==1
    phi=cyclo(n)
    def P(d):return divrem(1<<(d%n),phi)[1]
    def F(j,k):return P((j+v)*(k+2*L))^P((j+v)*(k-2*L))
    trio=[tuple(F(j-1,k)^F(j+1,k) for k in (0,e,-e)) for j in range(n)]
    for i,ti in enumerate(trio):
        hits=[]
        for j,tj in enumerate(trio):
            if i==j:continue
            u=phi
            for x,y in zip(ti,tj):u=pgcd(u,x^y)
            if u!=1:hits.append(u)
        assert all(pgcd(u,w)==1 for k,u in enumerate(hits) for w in hits[:k])
    ell=L//gcd(L,h*h)
    zero=(0,(0,)*L);D=(-B%L,(0,)*L)
    E0=(0,tuple((h*h*(j+pow(2,-1,L)))%L for j in range(L)))
    def mult(a,b):
        r,w=a;s,z=b
        return (r+s)%L,tuple((z[j]+w[(j+s)%L])%L for j in range(L))
    seen={zero};dq=deque([zero])
    while dq:
        t=dq.popleft()
        for u in (D,E0):
            w=mult(t,u)
            if w not in seen:seen.add(w);dq.append(w)
    assert len(seen)==L*ell*ell
    print(f"PASS L={L} h={h} B,C={B},{C}: lanes={lanes}, e={e}, component order={len(seen)}.")


if __name__=="__main__":
    for case in ((3,3,1,0),(3,5,2,2),(5,3,2,2),(7,3,4,3),(9,3,4,0),(9,5,4,4),
                 (15,3,2,0),(15,5,4,0),(21,3,2,0)):
        check(*case)
