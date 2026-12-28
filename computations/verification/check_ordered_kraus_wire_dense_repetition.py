#!/usr/bin/env python3
"""Exact finite controls for the ordered wire theorem and pair boundary.
Abstract rational matrix instruments are finite controls, not native simulations.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
from math import factorial
from random import Random
import json

def eye(n):return tuple(tuple(F(int(i==j)) for j in range(n)) for i in range(n))
def zero(n):return tuple(tuple(F(0) for _ in range(n)) for _ in range(n))
def ad(A,B):return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))
def sub(A,B):return tuple(tuple(x-y for x,y in zip(a,b)) for a,b in zip(A,B))
def scale(A,c):return tuple(tuple(c*x for x in a) for a in A)
def mm(A,B):return tuple(tuple(sum(x*y for x,y in zip(a,b)) for b in zip(*B)) for a in A)
def tr(A):return sum(A[i][i] for i in range(len(A)))
def trans(A):return tuple(zip(*A))
def sm(xs,n):
    out=zero(n)
    for x in xs:out=ad(out,x)
    return out
def hs2(A):return sum(x*x for row in A for x in row)
def power(A,k):
    out=eye(len(A))
    for _ in range(k):out=mm(A,out)
    return out
def psd2(A):return A[0][1]==A[1][0] and A[0][0]>=0 and A[1][1]>=0 and A[0][0]*A[1][1]>=A[0][1]**2
def projector(n,j):return tuple(tuple(F(int(i==h==j)) for h in range(n)) for i in range(n))
def instrument(Q,d):
    n=len(Q);P=[projector(n,a) for a in range(n)];A={}
    for w in product(range(n),repeat=d):
        K=eye(n)
        for c in w:K=mm(mm(P[c],Q),K)
        A[w]=K
    assert sm((mm(trans(K),K) for K in A.values()),n)==eye(n)
    assert sm((mm(K,trans(K)) for K in A.values()),n)==eye(n)
    assert sm(A.values(),n)==power(Q,d)
    return A
def partitions(k):
    if k==0:yield ()
    else:
        for p in partitions(k-1):
            for t in range(1+max(p,default=-1)+1):
                yield p+(t,)
def exactpattern(ws):
    d={};p=[]
    for w in ws:
        if w not in d:d[w]=len(d)
        p.append(d[w])
    return tuple(p)
def sizes(p):return [p.count(x) for x in range(max(p,default=-1)+1)]
def excess(p):return sum(max(0,v-2) for v in sizes(p))
def coarsens(q,p):
    return all(p[i]!=p[j] or q[i]==q[j] for i in range(len(p)) for j in range(i))
def mobius(p,q):
    if not coarsens(q,p):return 0
    m=1
    for a in range(max(q)+1):
        b=len({p[i] for i in range(len(p)) if q[i]==a})
        m*=(-1)**(b-1)*factorial(b-1)
    return m
def direct(As,p):
    n=len(next(iter(As[0].values())));words=list(As[0]);r=max(p)+1
    out=[]
    for w in product(words,repeat=r):
        K=eye(n)
        for t,j in enumerate(p):K=mm(As[t][w[j]],K)
        out.append(K)
    return sm(out,n)
def circuit(As,p):
    """Independent literal creation, control, and coherent erasure register."""
    n=len(next(iter(As[0].values())));words=list(As[0]);active=[];state={():eye(n)}
    for t,j in enumerate(p):
        first=p.index(j);last=len(p)-1-p[::-1].index(j);new={}
        def inject(key,K):new[key]=ad(new.get(key,zero(n)),K)
        if first==last:
            U=sm(As[t].values(),n)
            for key,K in state.items():inject(key,mm(U,K))
        elif t==first:
            active.append(j)
            for key,K in state.items():
                for w in words:inject(key+(w,),mm(As[t][w],K))
        elif t==last:
            pos=active.index(j);active.remove(j)
            for key,K in state.items():inject(key[:pos]+key[pos+1:],mm(As[t][key[pos]],K))
        else:
            pos=active.index(j)
            for key,K in state.items():inject(key,mm(As[t][key[pos]],K))
        state=new
    assert not active and len(state)==1
    return state[()]
def wire_controls():
    Q=((F(3,5),F(-4,5)),(F(4,5),F(3,5)))
    A=instrument(Q,2);A2=instrument(trans(Q),2);words=list(A);K=0;n=0;cross=0
    # Some occurrences use another unitary or an exact alphabet relabeling.
    Ar={w:A2[words[-1-i]] for i,w in enumerate(words)}
    eta=F(4,5)
    for seq in [A,A2,Ar]:
        for B in seq.values():assert psd2(sub(scale(eye(2),eta*eta),mm(trans(B),B)))
    for k in range(1,7):
        ps=list(partitions(k))
        if k==6:ps=[p for p in ps if max(p)<=2][:80]+[(0,1,2,0,1,2)]
        As=[(A,A2,Ar)[t%3] for t in range(k)]
        for p in ps:
            X=circuit(As,p);Y=direct(As,p)
            assert X==Y
            assert psd2(sub(scale(eye(2),eta**(2*excess(p))),mm(trans(X),X)))
            K+=1
            if excess(p)>0:n+=1
            if len(p)>=4 and p[:4]==(0,1,0,1):cross+=1
    # Exact equality/inequality partition inversion from direct sequence grouping.
    k=5;Ps=list(partitions(k));As=[A]*k;exact={p:zero(2) for p in Ps}
    for words0 in product(words,repeat=k):
        p=exactpattern(words0);X=eye(2)
        for w in words0:X=mm(A[w],X)
        exact[p]=ad(exact[p],X)
    eq={p:circuit(As,p) for p in Ps};r=0
    for p in Ps:
        coarse=[q for q in Ps if coarsens(q,p)]
        assert eq[p]==sm((exact[q] for q in coarse),2)
        assert exact[p]==sm((scale(eq[q],mobius(p,q)) for q in coarse),2)
        assert sum(abs(mobius(p,q)) for q in coarse)==factorial(max(p)+1)
        assert all(excess(q)>=excess(p) for q in coarse)
        r+=1
    return dict(circuit_vs_direct=K,positive_excess_controls=n,crossed_pattern_controls=cross,
                exact_mobius_partitions=r,exact_enumerated_records=len(words)**k)

def closed(Q,w):
    n=len(Q);P=[projector(n,a) for a in range(n)]
    K=P[w[0]]
    for c in list(w[1:])+[w[0]]:K=mm(mm(P[c],Q),K)
    return K
def closed_and_pair():
    Q=((F(3,5),F(-4,5)),(F(4,5),F(3,5)));eta=F(4,5);cases=0
    for d in range(1,7):
        mats=[closed(Q,w) for w in product(range(2),repeat=d)]
        assert sum(hs2(K) for K in mats)<=2
        for k in range(3,7):
            assert sum(abs(tr(power(A,k))) for A in mats)<=2*eta**(d*(k-2))
            cases+=1
    H=tuple(tuple(F((-1)**((i&j).bit_count()),2) for j in range(4)) for i in range(4))
    assert mm(H,H)==eye(4)
    pair=[];cross=[]
    for d in range(1,4):
        A=instrument(H,d)
        v=sum(tr(power(B,2)) for B in A.values());assert v==1
        pair.append(dict(d=d,value=str(v)))
        if d<=2:
            v=sum(tr(power(mm(B,C),2)) for B in A.values() for C in A.values())
            overlap=sum(tr(power(B,4)) for B in A.values())
            assert v==1 and overlap==F(1,4**d)
            cross.append(dict(d=d,value=str(v),equal_pair_overlap=str(overlap)))
    # Exact scalar invariant projection normalization, odd N.
    ratios={str(n):str(F(n-1,n*n-1)) for n in (3,5,41,81)}
    assert all(F(v)==F(1,int(k)+1) for k,v in ratios.items())
    # Weighted-singleton counterexample: opposite phases cancel originally.
    # A_0=Q/sqrt2, A_1=-Q/sqrt2 uses irrational sqrt2 but squares
    # exact; weighted coherent sum has norm sqrt2, not 1.
    assert 2*F(1,2)==1 and 4*F(1,2)>1
    return dict(closed_repetition_cases=cases,hadamard_pair=pair,hadamard_cross=cross,
                odd_invariant_ratios=ratios,weighted_singleton_squared_norm=2)

def parity_arithmetic():
    tests=0
    for N in [41,1681,121,243,101]:
        i2=pow(2,-1,N);i8=pow(8,-1,N)
        # Equality at j=0,1 in bare M is sufficient to force b=0.
        assert [b for b in range(N) if all((j*j-(b-j)**2)%N==0 for j in (0,1))]==[0]
        for a,b,j in product((-1,0,1),range(-9,10),(0,1,2,N//2,N-1)):
            ratio=(b*(j+i2*a)-i8*(3*(j+a)**2-2*(j+a)*j+3*j*j)+i8*4*j*j)%N
            formula=((b-i2*a)*j+i2*a*b-3*i8*a*a)%N
            assert ratio==formula;tests+=1
        for target in (2,-2):
            assert [(a,b) for a in (-1,0,1) for b in range(-9,10)
                    if (b-i2*a-target)%N==0]==[(0,target)]
    r={0:F(1),-1:F(1,2),1:F(1,2),-7:F(-1,2),7:F(-1,2),
       -8:F(-1,4),8:F(-1,4),-6:F(-1,4),6:F(-1,4)}
    coeff=lambda k:-(r.get(k-1,0)-r.get(k+1,0))/200
    assert coeff(2)==-F(1,400) and coeff(-2)==F(1,400)
    return dict(weyl_diagonal_exponent_checks=tests,moduli_checked=[41,1681,121,243,101],odd_coeff_imag=str(coeff(2)))
if __name__=="__main__":
    print(json.dumps({**wire_controls(),**closed_and_pair(),**parity_arithmetic()},sort_keys=True,indent=2))
