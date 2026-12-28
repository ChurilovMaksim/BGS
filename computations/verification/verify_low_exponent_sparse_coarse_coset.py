#!/usr/bin/env python3
"""Finite constituent checks of arbitrary low-exponent coarse quotients.
Exact conditional dual pullback under fixed quotient restriction, native sparse
preimage annihilator with extra R, and fused quotient kernels. No W6 limit.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter,defaultdict
from itertools import product
from functools import lru_cache
from math import gcd,lcm

def plus(a,b,n):return tuple((x+y)%n for x,y in zip(a,b))
def mul(c,a,n):return tuple(c*x%n for x in a)
def dot(a,b,n):return sum(x*y for x,y in zip(a,b))%n

def low_quotient_fibres():
    controls=proper=nontrivial=orthog=0
    for n in range(2,15):
        ds=[d for d in range(1,n+1) if n%d==0];G=list(product(range(n),repeat=2))
        for R,d,b1,b2 in product(ds,repeat=4):
          for C,Bcols,k0gens in [((1,0),((1,1),(0,1)),((1,1),(0,2))),((2,0),((2,2),(1,0)),((2,1),(1,1))),((2,4),((1,0),(-2,1)),((1,0),(2,0))),((1,3),((2,1),(1,4)),((1,3),(0,0))),((0,3),((1,1),(1,1)),((2,0),(0,1)))]:
            K0={tuple((k0gens[0][i]*x+k0gens[1][i]*y)*(n//R)%n for i in range(2)) for x in range(R) for y in range(R)}
            assert all(mul(R,k,n)==(0,0) for k in K0) and len(K0)<=R**2
            B={tuple((Bcols[0][i]*(n//b1)*x+Bcols[1][i]*(n//b2)*y)%n for i in range(2)) for x in range(b1) for y in range(b2)}
            BK={plus(x,y,n) for x in B for y in K0}
            Ks={x for x in range(d) if tuple(c*(n//d)*x%n for c in C) in BK}
            fibres=defaultdict(Counter)
            for g in G:
                if any(dot(g,y,n) for y in K0):continue
                sig=tuple((g[0]*cc[0]+g[1]*cc[1])%b for cc,b in zip(Bcols,(b1,b2)))
                fibres[sig][dot(g,C,n)%d]+=1
            for ct in fibres.values():
                base=next(iter(ct));want={k for k in range(d) if all((k-base)*x%d==0 for x in Ks)}
                assert set(ct)==want and len(set(ct.values()))==1 and len(ct)*len(Ks)==d
                controls+=1;proper+=1<len(Ks)<d;nontrivial+=len(K0)>1
                for x in range(d):
                    exps=Counter(k*x%d for k in ct)
                    if x in Ks:assert len(exps)==1
                    else:
                        assert len(exps)>1 and len(set(exps.values()))==1
                        vals=sorted(exps);assert all((z-vals[0])%(d//len(vals))==0 for z in vals)
                    orthog+=1
    return controls,proper,nontrivial,orthog

I=((1,0),(0,1));L=((3,-4),(-2,3));Linv=((3,4),(2,3));Z=((0,0),(0,0))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def addmat(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def scalemat(c,A):return tuple(tuple(c*x for x in row) for row in A)
@lru_cache(None)
def powL(m):
    z=I
    for _ in range(abs(m)):z=mm(z,L if m>=0 else Linv)
    return z
def minusI(A):return addmat(A,scalemat(-1,I))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mv(A,x,q):return tuple(sum(A[i][j]*x[j] for j in range(2))%q for i in range(2))
def poly(terms):
    A=Z
    for c,t in terms:A=addmat(A,scalemat(c,powL(t)))
    return A
@lru_cache(None)
def roots(m,q):
    A=minusI(powL(m));D=det(A);d=abs(D);assert q%d==0
    adj=((A[1][1],-A[0][1]),(-A[1][0],A[0][0]));t=q//D
    gens=[(t*adj[0][i]%q,t*adj[1][i]%q) for i in range(2)]
    out={(0,0)};todo=[(0,0)]
    while todo:
        x=todo.pop()
        for g in gens:
            y=plus(x,g,q)
            if y not in out:out.add(y);todo.append(y)
    assert len(out)==d
    return frozenset(out)

def native_sparse_low_exponent():
    tested=members=nontrivial=quotient_pairs=0
    Ds=[poly([(1,0),(2,1)]),poly([(1,-1),(-1,1)]),poly([(2,-2),(3,0),(1,3)]),poly([(1,2)]),poly([(3,0),(-2,1)])]
    for m in (1,2,3,4):
      for ns in [(),(1,),(2,),(3,),(1,2),(1,3),(2,3)]:
        q=lcm(*(abs(det(minusI(powL(i)))) for i in (m,*ns)))
        G=roots(m,q);Rset=sorted({d for d in (1,2,4,7,8,14,16,28,32,49,56,64) if q%d==0})
        # choose K0 from genuine roots in G_m, hence lies in common carrier
        for R in Rset:
          K0={x for x in G if mul(R,x,q)==(0,0)}
          assert len(K0)<=R**2
          B=set(K0)
          for i,n in enumerate(ns):B={plus(x,mv(Ds[i],y,q),q) for x in B for y in roots(n,q)}
          Q=I
          for n in ns:Q=mm(Q,minusI(powL(gcd(m,n))))
          for D in Ds:
            assert det(D)!=0
            Ks={x for x in G if mv(D,x,q) in B}
            T=scalemat(R,mm(D,Q));bound=abs(det(T));assert len(Ks)<=bound
            for x in Ks:
                assert mv(T,x,q)==(0,0) and mul(bound,x,q)==(0,0);members+=1
            tested+=1;nontrivial+=len(Ks)>1
            vals=[mv(D,x,q) for x in G];A=set(vals);ker=vals.count((0,0));inter=len(A&K0)
            assert sum(v in K0 for v in vals)==ker*inter and inter<=R**2
            quotient_pairs+=1
    return tested,nontrivial,members,quotient_pairs

if __name__=='__main__':
    print('Exact low-exponent conditional quotient fibres / proper / nontrivial K0 / orthogonality:',low_quotient_fibres())
    print('Actual native sparse low-exponent preimages / nontrivial / order checks / quotient kernels:',native_sparse_low_exponent())
    print('PASS; finite constituents only, no W6 asymptotic simulation.')
