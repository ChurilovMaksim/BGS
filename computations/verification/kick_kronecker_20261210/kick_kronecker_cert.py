#!/usr/bin/env python3
"""Find/check exact finite kick Galois cycle witnesses over splitting primes.

No approximation to the coupled unitary. Finite field arithmetic is pure Python.
"""
import argparse
import json
from math import gcd,isqrt


def must(x, msg):
    if not x:
        raise ArithmeticError(msg)


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def divisors(n):
    v=[]
    for d in range(2,isqrt(n)+1):
        if n%d==0:
            v.append(d)
            while n%d==0: n//=d
    if n>1: v.append(n)
    return v


def root(n,p):
    m=(p-1)//n
    for b in range(2,p):
        w=pow(b,m,p)
        if all(pow(w,n//q,p)!=1 for q in divisors(n)):
            return w
    raise ArithmeticError("root")


def char(n,p,w):
    # w primitive 4N-th root, canonical images i=w^N and zeta=w^4.
    i=pow(w,n,p); z=pow(w,4,p); half=pow(2,-1,p)
    cos=[(pow(z,j,p)+pow(z,-j,p))*half%p for j in range(n)]
    sin=[(pow(z,j,p)-pow(z,-j,p))*pow(2*i,-1,p)%p for j in range(n)]
    r=[(1-cos[7*j%n])*(1+cos[j])%p for j in range(n)]
    diag=[(cos[7*j%n]+r[j]*pow(10,-1,p)+r[j]*sin[j]*pow(100,-1,p)-pow(10,-1,p))%p
          for j in range(n)]
    h=(n+1)//2
    b2=[(r[(j+h)%n]*pow(200,-1,p))**2%p for j in range(n)]
    prev=[0]; curr=[1]
    cut=(-h)%n
    for k in range(n):
        j=(cut+1+k)%n
        t=[0]+curr.copy()
        for v,c in enumerate(curr): t[v]-=diag[j]*c
        for v,c in enumerate(prev): t[v]-=b2[(j-1)%n]*c
        prev,curr=curr,[v%p for v in t]
    return curr


def trim(f):
    while f and not f[-1]:f.pop()
    return f


def red(f,g,p):
    # g monic; input representatives need not be reduced.
    f=f.copy()
    for i in range(len(f)-1,len(g)-2,-1):
        c=f[i]%p
        if c:
            j=i+1-len(g)
            for k,b in enumerate(g[:-1]): f[j+k]-=c*b
    return trim([v%p for v in f[:len(g)-1]])


def norm(f,p):
    return [] if not f else [v*pow(f[-1],-1,p)%p for v in f]


def pgcd(a,b,p):
    a=norm(a,p);b=norm(b,p)
    while b:a,b=b,norm(red(a,b,p),p)
    return a


def mulmod(a,b,f,p):
    if not a or not b: return []
    prod=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        if v:
            for j,u in enumerate(b):prod[i+j]+=v*u
    return red(prod,f,p)


def pmod(a,b,f,p):
    r=[1]
    while b:
        if b&1:r=mulmod(r,a,f,p)
        b//=2
        if b:a=mulmod(a,a,f,p)
    return r


def xdiff(a,p):
    x=a+[0]*max(2-len(a),0)
    x[1]=(x[1]-1)%p
    return trim(x)


def irreducible(f,p):
    n=len(f)-1
    if n==1:return True
    x=[0,1]
    xp=pmod(x,p,f,p)
    if len(pgcd(f,xdiff(xp,p),p))!=1:return False
    # Precompute the Frobenius map relative to 1,X,...,X^(n-1).
    cols=[[1]]
    for _ in range(1,n):cols.append(mulmod(cols[-1],xp,f,p))
    rows=list(zip(*(c+[0]*(n-len(c)) for c in cols),strict=True))
    a=xp; checks={n//q for q in divisors(n)}
    for j in range(2,n+1):
        a=trim([sum(u*v for u,v in zip(row,a))%p for row in rows])
        if j in checks and len(pgcd(f,xdiff(a,p),p))!=1:return False
    return a==x


def linear_quotient(f,l,p):
    a=(-l[0])%p
    b=[0]*(len(f)-1);b[-1]=1
    for j in range(len(f)-3,-1,-1):b[j]=(f[j+1]+a*b[j+1])%p
    must((f[0]+a*b[0])%p==0,"linear quotient")
    return b


def signature(n,p,w,typ=None):
    f=char(n,p,w)
    l=pgcd(f,xdiff(pmod([0,1],p,f,p),p),p)
    if len(l)==1 and typ in (None,"n") and irreducible(f,p): return "n"
    if len(l)==2 and typ in (None,"n-1,1") and irreducible(linear_quotient(f,l,p),p):
        return "n-1,1"
    return None


def seek(n,limit=300):
    need={"n"} if prime(n) else {"n","n-1,1"}
    found={}
    for k in range(1,limit+1):
        p=k*4*n+1
        if p<=5 or not prime(p):continue
        w=root(4*n,p)
        sig=signature(n,p,w)
        if sig in need and sig not in found:
            found[sig]=[p,w]
            if need==set(found):break
    return found


def verify(record,through=None):
    if through is not None:
        must(set(record)=={str(n) for n in range(3,through+1,2) if n%7}, ("missing dimension", through))
    for ns,d in record.items():
        n=int(ns)
        must(n>=3 and n%2==1 and n%7, "outside modeled class")
        need={"n"} if prime(n) else {"n","n-1,1"}
        must(set(d)==need, ("incomplete",n))
        for sig,(p,w) in d.items():
            must(prime(p) and p>5 and (p-1)%(4*n)==0, ("prime",p))
            must(pow(w,4*n,p)==1 and all(pow(w,4*n//q,p)!=1 for q in divisors(4*n)),
                 ("order",w))
            must(signature(n,p,w,sig)==sig,("Frobenius witness failed",n,p,sig))
    print("verified exact projective nonresonance certificates:",",".join(record))


if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--find",type=int,nargs="*");a.add_argument("--limit",type=int,default=300)
    a.add_argument("--through",type=int);a.add_argument("--verify"); a.add_argument("--output")
    args=a.parse_args()
    if args.find:
        out={}
        for n in args.find:
            if gcd(n,14)!=1 or n<3:continue
            f=seek(n,args.limit)
            print(n,f,flush=True)
            out[str(n)]=f
        if args.output:
            with open(args.output,"w") as fp:json.dump(out,fp,indent=2);fp.write("\n")
    if args.verify:
        with open(args.verify) as fp: verify(json.load(fp),args.through)
