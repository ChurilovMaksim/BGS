#!/usr/bin/env python3
"""Exact group-ring replay of high-entropy offset holonomy and two Weyl seams."""
from collections import defaultdict
from itertools import product


def plus(x,y,n):
    return ((x[0]+y[0])%n,(x[1]+y[1])%n)


def minus(x,y,n):
    return ((x[0]-y[0])%n,(x[1]-y[1])%n)


def neg(x,n):
    return ((-x[0])%n,(-x[1])%n)


def sig(x,y,n):
    return (x[1]*y[0]-x[0]*y[1])%n


def cat(v,l,k,n):
    t=pow(l,k,n)
    return (t*v[0]%n,pow(t,-1,n)*v[1]%n)


def ring_reduce(a,p,n):
    """Reduction modulo the cyclotomic polynomial Phi_{p^k}, n=p^k."""
    q=n//p
    a=list(a)
    for j in range(q):
        c=a[n-q+j]
        for i in range(p):
            a[j+q*i]-=c
    return tuple(a[:n-q])


def ring_pair(a,b,n,phase=0):
    out=[0]*n
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    out[(i-j+phase)%n]+=x*y
    return out


def chrono(word,l,n,insertions=()):
    """Product of D_{u_j}M with a list of (date, grade) D insertions."""
    insertions=dict(insertions)
    a=(0,0)
    ph=0
    half=pow(2,-1,n)
    for j in range(len(word)+1):
        if j in insertions:
            b=cat(insertions[j],l,j,n)
            ph=(ph+sig(a,b,n)*half)%n
            a=plus(a,b,n)
        if j<len(word):
            b=cat(word[j],l,j,n)
            ph=(ph+sig(a,b,n)*half)%n
            a=plus(a,b,n)
    return a,ph


def trace_word(word,l,n,insertions=()):
    (a,b),ph=chrono(word,l,n,insertions)
    t=pow(l,len(word),n)
    half=pow(2,-1,n)
    out=[0]*n
    for x in range(n):
        if ((t-1)*x+a)%n==0:
            out[(ph+b*(x-a*half))%n]+=1
    return out


def check_seams():
    count=0
    n,p,l=5,5,2
    letters=((0,0),(1,0),(1,1))
    xis=((0,0),(1,0),(0,1),(2,3))
    for m in (1,2,3):
        words=list(product(letters,repeat=m))
        for u,w in product(words,repeat=2):
            a=chrono(u,l,n)[0]
            tu=trace_word(u,l,n)
            for h in range(m):
                v=w[h:]+w[:h]
                d=minus(chrono(v,l,n)[0],a,n)
                tv=trace_word(v,l,n)
                for xi in xis:
                    e=minus(xi,cat(xi,l,-m,n),n)
                    lhs=ring_pair(tu,tv,n,sig(xi,d,n))
                    ru=trace_word(u,l,n,((m,neg(e,n)),))
                    rw=trace_word(w,l,n,((h,neg(e,n)),))
                    rhs=ring_pair(ru,rw,n)
                    if ring_reduce(lhs,p,n)!=ring_reduce(rhs,p,n):
                        raise ArithmeticError((u,w,h,xi))
                    count+=1
    return count


def check_holonomy():
    n,p,l,m=25,5,2,4
    letters=((0,0),(1,0),(1,1))
    words=list(product(letters,repeat=m))
    t=pow(l,m,n)
    traces={w:trace_word(w,l,n) for w in words}
    nets={w:chrono(w,l,n)[0] for w in words}
    direct=defaultdict(lambda:[0]*n)
    for u,v in product(words,repeat=2):
        d=minus(nets[v],nets[u],n)
        val=ring_pair(traces[u],traces[v],n)
        direct[d]=[a+b for a,b in zip(direct[d],val)]
    # Coherent coefficients of U^m in the D_x M^m expansion.
    coeff=defaultdict(lambda:[0]*n)
    for u in words:
        x,ph=chrono(u,l,n)
        coeff[x][ph]+=1
    # Ad(U^m)=Ad(Σ c_x D_x) Ad(M^m). The diagonal for start w
    # requires lower echo grade x+(S^m-I)w.
    rhs=defaultdict(lambda:[0]*n)
    for w in product(range(n),repeat=2):
        sw=cat(w,l,m,n)
        d=minus(sw,w,n)
        for x,c in tuple(coeff.items()):
            y=plus(x,d,n)
            if y not in coeff:
                continue
            ph=(sig(x,sw,n)+sig(plus(x,sw,n),neg(y,n),n))*pow(2,-1,n)%n
            val=ring_pair(c,coeff[y],n,ph)
            rhs[d]=[a+b for a,b in zip(rhs[d],val)]
    for d in product(range(n),repeat=2):
        if ring_reduce(direct[d],p,n)!=ring_reduce(rhs[d],p,n):
            raise ArithmeticError(d)
    return n*n


if __name__=="__main__":
    print("exact word-pair, h, Fourier seam tests:",check_seams())
    print("exact transport holonomy classes:",check_holonomy())
