#!/usr/bin/env python3
"""Exact finite controls: log-arc support, chronological low-hit blocks, clipped
marks, and counted Palm with non-invariant tests. No numerical claim about FUP
constants, literal microscopic spectral convergence or asymptotic W6 phases."""
import sys
if sys.flags.optimize or not __debug__:
    raise RuntimeError("Run ordinary Python without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as Q
from itertools import product,combinations
from math import prod,comb
from random import Random
import json
rng=Random(21312132)
def ck(c,m):
    if not c: raise ArithmeticError(m)
def poly(ps):
    a=[Q(1)]
    for p in ps:
        b=[Q(0)]*(len(a)+1)
        for k,x in enumerate(a): b[k]+=x*(1-p); b[k+1]+=x*p
        a=b
    return a
def tplan(m,L):
    sizes=[L]*((m-1)//L)
    sides=(m-1)%L
    sizes[-1]+=sides
    return sizes
def arcs():
    n=0
    for m in range(10,95):
        for L in range(1,m//10+1):
            s=tplan(m,L);ck(min(s)>=L and max(s)<=2*L and sum(s)==m-1,"tile including reserved date")
            starts=[];t=1
            for z in s: starts.append((t,z));t+=z
            full=(1<<m)-1
            tiles=[(((1<<z)-1)<<t,z)for t,z in starts]
            for u in range(10*L,m+1):
                bits=(1<<u)-1
                for j in range(m):
                    if j: bits=((bits<<1)&full)|(bits>>(m-1))
                    k=sum(z for mask,z in tiles if bits&mask==mask)
                    ck(2*k>=u,"two cut blocks plus reserved date on the circle")
                    n+=1
    return n
def marks():
    n=0;e=Q(1,10**9)
    for b in range(1,10):
        for _ in range(45):
            t=b//4
            cats=[rng.randrange(3) for k in range(b)] # inner, transition, exterior
            p=[(1-e if c==0 else e if c==2 else Q(rng.randrange(1,19),19)) for c in cats]
            a=poly(p);w=[Q(0)]*(b+1)
            for s in product((0,1),repeat=b):
                w[sum(s)]+=prod(x if v else 1-x for x,v in zip(p,s))
            ck(a==w and sum(a)==1 and min(a)>=0,"Bernoulli polynomial vs exact schedule sum")
            hi=sum(a[t+1:]);i=cats.count(0);o=b-cats.count(2)
            clip=0 if o<=t else 1 if i>t else hi
            ck(abs(clip-hi)<=b*e,"both threshold equalities and transition")
            n+=len(w)
    for b in range(3,60):
        for t in range(1,b//2+1):
            eta=Q(t,b)
            ck(sum(comb(b,k) for k in range(t+1))*eta**t*(1-eta)**(b-t)<=1,"exact entropy majorant")
            n+=1
    return n
I=(1,0,0,1);O=(0,0,0,0)
def mm(X,Y):
    a,b,c,d=X;e,f,g,h=Y
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def add(X,Y,f=1):return tuple(x+f*y for x,y in zip(X,Y))
def seq(xs):
    a=I
    for x in xs:a=mm(x,a)
    return a
def block():
    n=0;bad=0
    for b in range(2,7):
        for _ in range(25):
            # Two balls at each date. The physical transfer is modeled by 2x2
            # noncommuting steps; each hit/miss factor is a diagonal scalar
            # made for that state before multiplying the one-step dynamics.
            U=[tuple(rng.randrange(-3,4)for _ in range(4))for t in range(b)]
            A=[[(rng.randrange(4),rng.randrange(4))for j in range(2)]for t in range(b)]
            # Integer weights in thirds and common per-date factor 9.
            def word(s0,s1):
                xs=[]
                for t in range(b):
                    v0,v1=A[t]; ps=[v0,v1];diag=[]
                    for i in [0,1]:
                        v=1
                        for z,ss in enumerate([s0,s1]):
                            v*=3 if ss is None else ps[z][i] if ss[t] else 3-ps[z][i]
                        diag.append(v)
                    xs.append(mm((diag[0],0,0,diag[1]),U[t]))
                return seq(xs)
            # Omitted events at least one low bit: direct sum over every
            # 4-letter word vs inclusion-exclusion over proper symbols only.
            ws=list(product((0,1),repeat=b));low=[s for s in ws if sum(s)<=b//4]
            direct=O
            for x in ws:
                for y in ws:
                    if x in low or y in low: direct=add(direct,word(x,y))
            ie=O
            for x in low:
                ie=add(ie,word(x,None));ie=add(ie,word(None,x))
                for y in low:ie=add(ie,word(x,y),-1)
            ck(direct==ie,"ordered operator hit/miss block IE")
            high=add(word(None,None),direct,-1)
            if mm(high,direct)!=mm(direct,high):bad+=1
            n+=1
    # Across blocks with no commutation.
    for s in range(1,8):
        for _ in range(12):
            u=[tuple(rng.randrange(-3,4)for _ in range(4))for j in range(s)]
            v=[tuple(rng.randrange(-2,3)for _ in range(4))for j in range(s)]
            lhs=seq([add(a,b,-1) for a,b in zip(u,v)])
            rhs=O
            for mask in range(2**s):
                rhs=add(rhs,seq([v[j] if mask>>j&1 else u[j] for j in range(s)]),(-1)**mask.bit_count())
            ck(lhs==rhs,"ordered product over multiple retained blocks"); n+=1
    ck(bad>20,"negative control noncommuting case genuinely detected")
    return n,bad
def roots():
    rows=[];bad=0;noninv=0
    for D,N in ((6,3),(8,3),(9,3),(10,5)):
        X=list(product(range(D),repeat=2))
        def F(z):a,b=z;return ((3*a-4*b)%D,(-2*a+3*b)%D)
        def dist(z,w):return max(min((a-b)%D,(b-a)%D)for a,b in zip(z,w))
        orb={};cycles=[]
        for z in X:
            if z in orb:continue
            o=[z];x=F(z)
            while x!=z:o.append(x);x=F(x)
            idx=len(cycles);cycles.append(tuple(o))
            for x in o:orb[x]=idx
        from math import lcm
        m=lcm(*(len(o)for o in cycles))
        def T(x,y):return int(orb[x]!=orb[y] and any(N*(a-b)%D for a,b in zip(x,y)))
        ref=exact=wrong=Q(0);np=0;center=(0,0)
        for i,P in enumerate(cycles):
            for j,S in enumerate(cycles):
                if i==j:continue
                xx=sum(dist(x,center)<=1 for x in P);yy=sum(dist(y,center)<=1 for y in S)
                if xx*yy==0:continue
                # W_x W_y any positive independently invariant mark; each
                # cycle of length d is visited exactly m/d times.
                w=Q(xx*yy,len(P)*len(S));beta=((i%7)-3)*((j%7)-3)
                rect=[(x,y)for x in P for y in S]; nn=sum(dist(x,y)<3 for x,y in rect)*(m//len(P))*(m//len(S))
                ck(nn>=xx*yy*(m//len(P))*(m//len(S))>0,"actual torus repeated orbit witness counts")
                avg=Q(sum(T(x,y) for x,y in rect),len(rect))
                noninv+=int(0<avg<1)
                for x,y in rect:
                    ref+=w*beta*T(x,y)
                    if dist(x,y)<3:
                        exact+=Q(m*m,nn)*w*beta*avg
                        wrong+=Q(m*m,nn)*w*beta*T(x,y)
                    np+=1
        ck(exact==ref,"Palm test requires independently rerooted test average")
        bad+=int(wrong!=ref);rows.append([D,N,m,np])
    ck(bad>0 and noninv>0,"negative controls: fixed displacement is not separately invariant")
    return rows,bad,noninv
def gaps():
    # Exhaustive fair binary indicator samples, comparing all-window
    # lower recurrence and a disjoint-window upper bound, no BGS inference.
    n=0
    for m in range(3,14):
        for u in range(1,min(6,m)+1):
            k=0
            for w in product((0,1),repeat=m):
                if all(any(w[(s+t)%m]for t in range(u))for s in range(m)):k+=1
            ck(Q(k,2**m)<=(1-Q(1,2**u))**(m//u),"every cyclic interval implies disjoint tests")
            n+=2**m
    return n
if __name__=="__main__":
    print(json.dumps(dict(status="PASS",cyclic_arcs=arcs(),positive_schedule_and_entropy=marks(),chronological_and_noncommuting=block(),exact_toral_palm_negative=roots(),all_window_binary_controls=gaps(),scope="finite combinatorics only; asymptotic W6, FUP and Gibbs input not tested"),sort_keys=True))
