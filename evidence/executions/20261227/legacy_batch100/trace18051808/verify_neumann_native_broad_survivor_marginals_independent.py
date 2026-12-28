#!/usr/bin/env python3
"""Independent exact finite guards for e488fd0e... survivor-marginal proof.
Checks actual entangled Weyl/Husimi marginal convolution, block trace and
phase-test identities, weighted/window estimates. No analytic gap certified.
Only integer cyclotomic polynomials and rational arithmetic are used.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from itertools import product
import random


def need(ok, what):
    if not ok:
        raise RuntimeError(what)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scale(a,c):
    return tuple(c*x for x in a)


def mul(a,b):
    p=len(a); c=[0]*p
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                c[(i+j)%p]+=x*y
    return tuple(c)


def star(a):
    return a[:1]+a[:0:-1]


def equal_phi(a,b):
    # p prime, Phi_p=1+z+...+z^(p-1), exact representative comparison
    c=add(a,scale(b,-1)); return all(x==c[0] for x in c)


def Dcomb(p,psi,ops):
    # D_(a,b) f(x)=e_p(a(x+b/2)) f(x+b). Vector is monomial path.
    v=[(psi[x],0) for x in range(p)]
    for a,b in reversed(ops):
        inv2=(p+1)//2
        v=[(v[(x+b)%p][0],(v[(x+b)%p][1]+a*(x+inv2*b))%p) for x in range(p)]
    return v


def overlap(p,u,v):
    w=[0]*p
    for (a,e),(b,f) in zip(u,v):
        w[(f-e)%p]+=a*b
    return tuple(w)


def check_conv(p,ds,bases):
    V=list(product(range(p),repeat=2)); z=(0,)*p
    psi=[(-1)**x*(x+1) for x in range(p)]
    rng=random.Random(p)
    # Entangled deterministically selected coefficients: both individual
    # marginals repeat labels; one positive and one negative amplitude.
    vc=[(V[0],V[0],3),(V[0],V[1],-2),(V[1],V[0],1),
        (V[1],V[1],4),(V[-1],V[2],-3),(V[2],V[-1],2),
        (V[3],V[4],1)]
    def ov(d,x,v):
        u=tuple((a+b)%p for a,b in zip(d,x))
        return overlap(p,Dcomb(p,psi,[u]),Dcomb(p,psi,[v,x]))
    def A(v,d):
        w=tuple((a-b)%p for a,b in zip(v,d)); a=overlap(p,Dcomb(p,psi,[]),Dcomb(p,psi,[w]))
        return mul(a,star(a))
    a1={v for v,_,_ in vc}; a2={w for _,w,_ in vc}
    allv=a1|a2
    cache={(d,x,v):ov(d,x,v) for d in V for x in V for v in allv}
    cnt=0; translates=0
    for d,e in ds:
        out=z
        for x,y in product(V,repeat=2):
            amp=z
            for u,v,c in vc:
                amp=add(amp,scale(mul(cache[d,x,u],cache[e,y,v]),c))
            out=add(out,mul(amp,star(amp))); translates+=1
        expected=z
        for u,v,c in vc:
            expected=add(expected,scale(mul(A(u,d),A(v,e)),p**4*c*c))
        need(equal_phi(out,expected),f'entangled convolution p={p},d={d},e={e}')
        cnt+=1
    # Exact ambiguity normalization: sum |<psi,D_b psi>|²=p ||psi||^4.
    amb=z
    for v in V:
        amb=add(amb,A(v,(0,0)))
    need(equal_phi(amb,(p*sum(x*x for x in psi)**2,)+(0,)*(p-1)),f'ambiguity mass p={p}')
    return cnt,translates


def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]


def matstar(A):
    return [list(map(complex.conjugate,col)) for col in zip(*A)]


def trace(A):
    return sum(A[i][i] for i in range(len(A)))


def kron(A,B):
    m=len(A); n=len(B)
    return [[A[i//n][j//n]*B[i%n][j%n] for j in range(m*n)] for i in range(m*n)]


def check_phase():
    # Gaussian integer entries bounded well within exact binary arithmetic;
    # assert integral whole-number traces/components; no rounding employed.
    cnt=0
    for n in range(2,7):
        rng=random.Random(n)
        for k in range(12):
            perm=list(range(n)); rng.shuffle(perm)
            omega=[1+0j,1j,-1+0j,-1j]
            W=[[omega[(i+k)%4] if j==perm[i] else 0j for j in range(n)] for i in range(n)]
            n2=n*n; V=kron(W,W)
            S=[[1+0j if (j//n,j%n)==(i%n,i//n) else 0j for j in range(n2)] for i in range(n2)]
            need(trace(matmul(V,S))==trace(matmul(W,W)),'swap trace')
            tw=trace(W)
            need(trace(V)==tw**2,'tensor trace')
            for sign in (-1,1):
                P2=[[int(i==j)+sign*S[i][j] for j in range(n2)] for i in range(n2)]
                need(trace(matmul(V,P2))==tw**2+sign*trace(matmul(W,W)),'block trace doubled')
                need(trace(P2)==n*(n+sign),'block dimensions doubled')
            # Arbitrary Gaussian integral F, including mixed-block operators.
            A=[[complex(rng.randrange(-2,3),rng.randrange(-2,3)) for j in range(n2)] for i in range(n2)]
            As=matstar(A); VAs=matmul(V,A); AV=matmul(A,V)
            for alpha in omega:
                D=[[a-alpha*b for a,b in zip(row,col)] for row,col in zip(VAs,AV)]
                lhs=trace(matmul(V,matmul(A,As)))-alpha*trace(matmul(V,matmul(As,A)))
                rhs=trace(matmul(D,As))
                need(lhs==rhs,'mixed-block phase-test trace')
                sq=lambda x: int(x.real)**2+int(x.imag)**2
                # Cauchy--Schwarz in unnormalized HS; all terms integral.
                need(sq(rhs)<=sum(sq(x) for row in D for x in row)*sum(sq(x) for row in A for x in row),'phase bound')
                cnt+=1
    return cnt


def check_windows():
    cnt=0
    for n in range(2,65):
        for j in range(1,n):
            v=list(range(n))
            for edge in range(n-1):
                c=sum(1 for t in range(n-j) if t<=edge<t+j)
                need(c<=j,'lag incidence'); cnt+=1
        M=2*(n//2)
        # disjoint equal padded windows: maximal greedily chosen windows
        # imply every original center lies less than M from one chosen center.
        rng=random.Random(n)
        bad=[t for t in range(4*n) if rng.random()<.8]
        kept=[]
        for t in bad:
            if not kept or t-kept[-1]>=M: kept.append(t)
        need(all(any(0<=t-s<M for s in kept) for t in bad),'greedy cover')
        need(len(bad)<=M*len(kept),'greedy count'); cnt+=2
    return cnt


def main():
    V3=list(product(range(3),repeat=2)); V5=list(product(range(5),repeat=2))
    ds3=list(product(V3,repeat=2)); ds5=[(V5[i],V5[(7*i+11)%25]) for i in range(25)]
    d1,t1=check_conv(3,ds3,None); d2,t2=check_conv(5,ds5,None)
    z=check_phase(); w=check_windows()
    print(f'PASS entangled exact cyclotomic convolution: {d1+d2} difference pairs, {t1+t2} common-translate pairs, p=3,5; 2 exact ambiguity masses')
    print(f'PASS exact Gaussian-integer mixed-block phase / Sym-Alt trace tests: {z}')
    print(f'PASS lag/window incidence and greedy count: {w}')
    print('Scope: finite algebraic constituent guards only, not conditional missing half-gap.')

if __name__=='__main__': main()
