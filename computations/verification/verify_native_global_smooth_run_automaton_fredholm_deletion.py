#!/usr/bin/env python3
"""Exact finite noncommuting automaton/Schur/selector controls."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from fractions import Fraction as F
import itertools
import json
import random


def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def zero(n):return [[F(0) for j in range(n)] for i in range(n)]
def add(A,B):return [[x+y for x,y in zip(ar,br)] for ar,br in zip(A,B)]
def scale(A,z):return [[z*x for x in row] for row in A]
def sub(A,B):return add(A,scale(B,-1))
def mm(A,B):
    n=len(A)
    return [[sum((A[i][k]*B[k][j] for k in range(n)),F(0)) for j in range(n)] for i in range(n)]
def trace(A):return sum((A[i][i] for i in range(len(A))),F(0))
def power(A,p):
    z=eye(len(A))
    for _ in range(p):z=mm(z,A)
    return z
def det(A):
    a=[row.copy() for row in A];n=len(a);out=F(1)
    for i in range(n):
        k=next((k for k in range(i,n) if a[k][i]),None)
        if k is None:return F(0)
        if k!=i:a[k],a[i]=a[i],a[k];out=-out
        pivot=a[i][i];out*=pivot
        for k in range(i+1,n):
            v=a[k][i]/pivot
            for j in range(i+1,n):a[k][j]-=v*a[i][j]
            a[k][i]=0
    return out
def inverse(A):
    n=len(A);a=[row.copy()+ar for row,ar in zip(A,eye(n))]
    for i in range(n):
        k=next(k for k in range(i,n) if a[k][i])
        a[k],a[i]=a[i],a[k]
        v=a[i][i];a[i]=[x/v for x in a[i]]
        for k in range(n):
            if k!=i:
                v=a[k][i];a[k]=[x-v*y for x,y in zip(a[k],a[i])]
    return [row[n:] for row in a]


def states(rs):
    return [(0,0)]+[(i,j) for i,r in enumerate(rs,1) for j in range(1,r)]
def autom(rs,ops):
    st=states(rs);n=len(ops[0]);A=zero(len(st)*n)
    for col,(s,j) in enumerate(st):
        choices=[((0,0),0)]
        for i,r in enumerate(rs,1):
            if i!=s:choices.append(((i,1),i))
            elif j<r-1: choices.append(((i,j+1),i))
        for dst,i in choices:
            row=st.index(dst)
            for a in range(n):
                for b in range(n):
                    A[row*n+a][col*n+b]+=ops[i][a][b]
    return A


def safe(word,rs):
    m=len(word)
    for i,r in enumerate(rs,1):
        for j in range(m):
            if all(word[(j+s)%m]==i for s in range(r)):return False
    return True


def word_trace(word,ops):
    U=eye(len(ops[0]))
    for i in word:U=mm(ops[i],U)
    return trace(U)


def check_word_history(rs,word):
    st=states(rs);valid=0
    for start in st:
        s,j=start
        for i in word:
            if i==0:s,j=0,0
            elif i!=s:s,j=i,1
            elif j<rs[i-1]-1:j+=1
            else:break
        else:
            if (s,j)==start:valid+=1
    assert valid==int(safe(word,rs))


def check_fredholm(ops,rs):
    A=autom(rs,ops);F0=ops[0];Ts=ops[1:];n=len(F0);E=F0
    for T in Ts:E=add(E,T)
    exact_det=exact_trace=exact_history=0
    for z in (F(1,11),F(-2,13),F(2,7)):
        perturb=zero(n);fac=F(1);prod=F(1)
        for T,r in zip(Ts,rs):
            Q=scale(T,z);tail=power(Q,r)
            assert det(sub(eye(n),Q)) and det(sub(eye(n),tail))
            correction=mm(mm(sub(eye(n),Q),tail),inverse(sub(eye(n),tail)))
            perturb=add(perturb,correction)
            fac*=det(sub(eye(n),tail))/det(sub(eye(n),Q))
            prod*=det(sub(eye(n),Q))
        lhs=det(sub(eye(len(A)),scale(A,z)))
        rhs=fac*det(add(sub(eye(n),scale(E,z)),perturb))
        assert lhs==rhs
        if len(Ts)==1:
            rhs=det(add(sub(eye(n),scale(E,z)),scale(mm(F0,power(Ts[0],rs[0])),z**(rs[0]+1))))
            assert lhs*prod==rhs
        exact_det+=1
    P=eye(len(A))
    for m in range(1,7):
        P=mm(P,A)
        target=F(0)
        for wd in itertools.product(range(len(ops)),repeat=m):
            check_word_history(rs,wd)
            exact_history+=1
            if safe(wd,rs):target+=word_trace(wd,ops)
        assert trace(P)==target
        if m<=min(rs):
            assert target+sum((trace(power(T,m)) for T in Ts),F(0))==trace(power(E,m))
        exact_trace+=1
    return exact_det,exact_trace,exact_history


def selector_controls():
    rng=random.Random(778287)
    count=0
    for rs in ((2,),(2,3),(3,2,4)):
        K=len(rs)
        for m in (1,3,5,6):
            b=[];c=[]
            for j in range(m):
                nums=[rng.randrange(1,7) for _ in range(K+1)]
                s=sum(nums);row=[F(x,s) for x in nums]
                # Allow small sign/normalization error as actual Fourier approximation does.
                rr=[x+F(rng.randrange(-3,4),10000) for x in row]
                b.append(row);c.append(rr)
            eps=max(sum(abs(x-y) for x,y in zip(u,v)) for u,v in zip(b,c))
            def prod(seq):return math_prod(seq)
            tot=F(0);selb=F(0);selc=F(0)
            for wd in itertools.product(range(K+1),repeat=m):
                x=prod(b[j][i] for j,i in enumerate(wd))
                y=prod(c[j][i] for j,i in enumerate(wd))
                tot+=abs(x-y)
                if safe(wd,rs):selb+=x;selc+=y
            assert 0<=selb<=1
            assert abs(selc-selb)<=tot<=m*eps*(1+eps)**(m-1)
            count+=1
    return count

def math_prod(seq):
    p=F(1)
    for x in seq:p*=x
    return p


def main():
    rng=random.Random(779211)
    d=t=h=cases=0
    for rs in ((2,),(3,),(4,),(2,2),(2,4),(3,2),(2,3,2)):
        for _ in range(2):
            ops=[[[F(rng.randrange(-5,6),17) for _ in range(2)] for _ in range(2)] for i in range(len(rs)+1)]
            a,b,c=check_fredholm(ops,rs)
            d+=a;t+=b;h+=c;cases+=1
    print(json.dumps({"noncommuting_configurations":cases,"exact_fredholm_schur_checks":d,
                      "exact_complete_trace_checks":t,"exact_cyclic_state_history_checks":h,
                      "exact_selector_telescoping_checks":selector_controls(),
                      "scope":"rational finite automaton/determinant algebra only; no native asymptotic inference"},
                     sort_keys=True))
if __name__=="__main__":
    main()
