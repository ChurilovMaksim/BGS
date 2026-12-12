"""Exact checks of raw_boolean_interval_exchange, no floating point.

The 4-letter unitary is a finite comparison. The large-N estimate uses
the analytically proved uniform gap for the actual Weyl transfer.
"""

if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from itertools import product
from math import prod




D=range(4)
def neg(a):
    return a^2
Q=[[ (4,-2,1,2)[(a-b)%4] for b in D] for a in D]  # denominator 5
for a,b in product(D,repeat=2):
    assert Q[neg(a)][neg(b)]==Q[a][b]
    assert sum(Q[c][a]*Q[c][b] for c in D)==25*int(a==b)
P=[[int(a==b) for b in D] for a in D]
powers=[P]
for _ in range(16):
    P=[[sum(Q[a][c]**2*P[c][b] for c in D) for b in D] for a in D]
    powers.append(P)


def pairings(k):
    p=[None]*k
    def step():
        if None not in p:
            if all(p[(i+1)%k]!=(p[i]+1)%k for i in range(k)):
                yield tuple(p)
            return
        i=p.index(None)
        for j in range(i+1,k):
            if p[j] is not None:continue
            p[i],p[j]=j,i
            yield from step()
            p[i]=p[j]=None
    yield from step()


def rho(p):
    return tuple((p[i-1]+1)%len(p) for i in range(len(p)))


def letters(p):
    reps=[i for i,j in enumerate(p) if i<j]
    for a in product(D,repeat=len(reps)):
        word=[None]*len(p)
        for i,v in zip(reps,a):
            word[i]=v
            word[p[i]]=neg(v)
        yield tuple(word)


def starts(lengths):
    out=[0]
    for t in lengths[:-1]:
        out.append(out[-1]+t)
    return out


def lies(p,vec,sign=1):
    return all(vec[i]==sign*vec[j] for i,j in enumerate(p))


def paired(p,vec):
    return all(vec[i]==neg(vec[j]) for i,j in enumerate(p))


def exchange(s,d,m):
    a=[None]*m
    for i,(x,u) in enumerate(zip(s,d)):
        for j in range(x,s[i+1] if i+1<len(s) else s[0]+m):
            a[j%m]=(j+u)%m
    assert len(set(a))==m and None not in a
    return tuple(a)


def offset(p,s):
    return tuple(s[j]-s[i] for i,j in enumerate(p))


def moves(p,lengths,L):
    k=len(p)
    for e in product((0,1),repeat=k):
        if not any(e) or not lies(p,e) or not lies(rho(p),e):continue
        if all(lengths[i]+e[i]-e[(i+1)%k]>=L for i in range(k)):
            yield e


def endpoint_replay():
    schemes=words=seams=shifts=canon=0
    for k in (4,6,8):
        h=k//2
        for p in pairings(k):
            R=rho(p)
            reps=[i for i,j in enumerate(p) if i<j]
            for size in product(range(2,5),repeat=h):
                m=2*sum(size)
                if m>12 and not (p==(1,0,4,7,2,6,5,3) and size==(2,3,2,2)):continue
                lengths=[None]*k
                for i,w in zip(reps,size):lengths[i]=lengths[p[i]]=w
                s=starts(lengths)
                d=offset(p,s)
                a=exchange(s,d,m)
                assert all(a[a[i]]==i and a[i]!=i for i in range(m))
                assert all((d[i]-d[i-1])%m for i in range(k))
                nudges=[(e,exchange([t-v for t,v in zip(s,e)],d,m))
                        for e in moves(p,lengths,2)]
                assert nudges
                schemes+=1
                direct=defaultdict(int)
                good=defaultdict(int)
                for u in letters(a):
                    words+=1
                    b=tuple(u[t-1] for t in s)
                    assert paired(R,b)
                    z=prod(Q[u[i]][u[i-1]] for i in range(m))
                    direct[b]+=z
                    keep=True
                    for e,a2 in nudges:
                        assert paired(a2,u)==all(not e[i] or
                                     b[p[i]]==neg(b[i]) for i in range(k))
                        shifts+=1
                        if paired(a2,u):keep=False
                    if keep:good[b]+=z
                leading=canonical=0
                for b in letters(R):
                    total=rank=0
                    for x in letters(p):
                        seams+=1
                        edge=prod(Q[x[i]][b[i]] for i in range(k))
                        total+=edge*prod(powers[lengths[i]-1]
                                         [b[(i+1)%k]][x[i]] for i in reps)
                        rank+=edge
                    # Equations I5 and I6, with all 5^m cleared.
                    assert direct[b]==total
                    assert rank==5**k*int(paired(p,b))
                    leading+=rank
                    keep=not any(all(not e[i] or b[p[i]]==neg(b[i])
                                     for i in range(k)) for e,_ in nudges)
                    assert good[b]==total*int(keep)
                    canonical+=rank*int(keep)
                    canon+=int(keep)
                c=components(p)[0]
                assert leading==5**k*4**c and canonical==0
    print("arc schemes / words / seam assignments / one-step checks / canonical endpoints",
          schemes,words,seams,shifts,canon)


def components(p):
    r=rho(p)
    groups=[None]*len(p)
    parity=[None]*len(p)
    count=0
    for i in range(len(p)):
        if groups[i] is not None:continue
        todo=[(i,1)]
        while todo:
            u,sign=todo.pop()
            if groups[u] is not None:
                assert (groups[u],parity[u])==(count,sign)
                continue
            groups[u],parity[u]=count,sign
            todo.extend(((p[u],-sign),(r[u],-sign)))
        count+=1
    return count,groups,parity


def midpoint_replay():
    cases=arcs=tight=earlier=0
    for k in (4,6,8):
        for p in pairings(k):
            c,g,sign=components(p)
            for b in product(range(-2,3),repeat=c):
                if not any(b):continue
                delta=[b[g[i]]*sign[i] for i in range(k)]
                assert lies(p,delta,-1) and lies(rho(p),delta,-1)
                lengths=[None]*k
                for i,j in enumerate(p):
                    if i<j:
                        lengths[i]=200
                        lengths[j]=200+delta[(i+1)%k]-delta[i]
                s=starts(lengths)
                t=[x+w for x,w in zip(s,delta)]
                m=sum(lengths)
                d=[t[j]-s[i] for i,j in enumerate(p)]
                assert all((d[i]-d[i-1])%m for i in range(k))
                a=exchange(s,d,m)
                inv=exchange(t,d,m)
                assert all(inv[a[i]]==i for i in range(m))
                D0=sum(u!=v for u,v in zip(a,inv))
                L=min(lengths)
                assert D0==sum(map(abs,delta)) and 0<10*D0<L
                mid=[(x+y)//2 for x,y in zip(s,t)]
                assert all((mid[i]-mid[i-1])%m>=L for i in range(k))
                alpha=exchange(mid,d,m)
                assert all(alpha[i] in (a[i],inv[i]) and alpha[alpha[i]]==i
                           and alpha[i]!=i for i in range(m))
                cases+=1
                arcs+=k
            # Near witnesses with tight arcs and nonidentical moves.
            for b in product(range(-1,2),repeat=c):
                if not any(b):continue
                delta=[b[t] for t in g]
                lengths=[200+max(0,delta[i]-delta[(i+1)%k])
                         for i in range(k)]
                assert lies(p,lengths)
                m=sum(lengths)
                s=starts(lengths)
                d=offset(p,s)
                t=[x+w for x,w in zip(s,delta)]
                x,y=exchange(s,d,m),exchange(t,d,m)
                if not any(w<0 for w in delta):
                    x,y=y,x
                    s=t
                    delta=[-w for w in delta]
                    lengths=[(s[(i+1)%k]-s[i])%m for i in range(k)]
                e=tuple(int(v<0) for v in delta)
                assert e in moves(p,lengths,200)
                z=exchange([u-v for u,v in zip(s,e)],d,m)
                assert all(z[i] in (x[i],y[i]) for i in range(m))
                tight+=1
                earlier+=int(any(w>0 for w in delta))
    assert earlier>0
    print("noninvolutions / rounded arcs / tight shifts / mixed shifts",
          cases,arcs,tight,earlier)


endpoint_replay()
midpoint_replay()
