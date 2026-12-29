"""Oriented complete record enumeration plus finite hyperbolic/POVM guards; no assertion of a native asymptotic simulation."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import Counter,defaultdict
from itertools import product
from decimal import Decimal as D,getcontext
from math import gcd
from fractions import Fraction as F
import json
import numpy as np
from verify_native_cyclic_force_codes_finite import I,Z,roots,mats,house,nrm,mul,bar,sm,add,shift
getcontext().prec=85
stats=Counter()
def check(x,k):
    if not x:raise RuntimeError(k)
    stats[k]+=1
def az(z):return D(nrm(z)).sqrt()
def prodz(xs):
    a=I
    for z in xs:a=mul(a,z)
    return a
def dense_pos(T,R):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*R)] for row in T]
def powr(P,e):
    n=len(P);A=[[int(i==j) for j in range(n)] for i in range(n)]
    for _ in range(e):A=dense_pos(A,P)
    return A

def test_record(n,uns,m,ss):
    n=len(uns);S=tuple(ss);u=uns;z=n**m
    X=[[(u[a][v],u[b][v]) for v in range(n)] for a,b in product(range(n),repeat=2) if a!=b]
    X=[[mul(h,bar(t)) for h,t in row] for row in X]
    V=[(a,b) for a,b in product(range(n),repeat=2) if a!=b];to={w:i for i,w in enumerate(V)}
    Y=[[mul(u[j][a],bar(u[j][b])) for a,b in V] for j in range(n)]
    P=[[nrm(c) for c in row] for row in u]
    hs=[(j-i)%m or m for i,j in zip(S,S[1:]+S[:1])]
    middle=[];gapK=[];Pows={}
    def zz(A):return [[(x,0) for x in row] for row in A]
    for i,h in zip(S,hs):
        if h<=3:
            see=()
            if h==1: G=[[mul(u[a][c],bar(u[b][d])) for c,d in V] for a,b in V]
            else:G=mats(X,mats(zz(powr(P,h-2)),Y))
            E=[[az(c) for c in row] for row in G];at=lambda A,B,key,G=G:G[A][B]
        else:
            t=max(1,(3*(h-2))//16)
            see=tuple((i+q)%m for q in range(t+1,h-t))
            A1=mats(X,zz(powr(P,t)));B1=mats(zz(powr(P,t)),Y);K=powr(P,h-2*t-2)
            E=dense_pos([[az(q) for q in row] for row in A1],dense_pos(K,[[az(q) for q in row] for row in B1]))
            def at(A,B,key,A1=A1,B1=B1,P=P):
                p=1
                for a,b in zip(key,key[1:]):p*=P[a][b]
                return mul(mul(A1[A][key[0]],(p,0)),B1[key[-1]][B])
        middle.append(see);gapK.append((E,at))
    E=gapK[0][0]
    for Z0,_ in gapK[1:]:E=dense_pos(E,Z0)
    active=tuple(sorted(S));seen=tuple(sorted(x for b in middle for x in b))
    words=list(product(range(n),repeat=m))
    f={x:prodz(u[a][b] for a,b in zip(x,shift(x))) for x in words}
    actual={}
    for x in words:
        for delta in product(range(1,n),repeat=len(S)):
            y=list(x)
            for i,d in zip(S,delta):y[i]=(y[i]+d)%n
            y=tuple(y)
            key=tuple(to[x[i],y[i]] for i in S),tuple(tuple(x[j] for j in v) for v in middle)
            w=mul(f[x],bar(f[y]));actual[key]=add(actual.get(key,Z),w)
    for (a,e),v in actual.items():
        pred=prodz(gapK[j][1](a[j],a[(j+1)%len(S)],e[j]) for j in range(len(S)))
        check(pred==v,'exact_full_signed_record_joint_changed_pairs_and_common_labels')
    val=sum(az(v) for v in actual.values());tr=sum(E[i][i] for i in range(len(E)))
    check(abs(val-tr)<=D('1e-74')*max(1,tr),'all_record_counting_tv_equals_positive_gap_product')
    if n==2 and all(h>=3 for h in hs):
        check(val==0,'flat_gap_interior_cancellation')
        check(any(nrm(f[x])>0 for x in words),'full_visibility_can_destroy_hidden_zero')
    return len(actual)

def test_cusp():
    # One-dimensional fixed-return normal forms, true conjugacies u->sign(u)|u|^gamma.
    for slow in (F(4,5),F(6,5),F(4,3)):
        for exponent in (F(7,6),F(5,4),F(21,20)):
            gamma=slow*exponent
            for q in (10,30,70):
                # Rational parameter t=2^(-Q); use exact integral exponents on matched grids.
                Q=q*gamma.denominator*slow.denominator*exponent.denominator
                r=F(1,2**Q)
                u=F(1,2**(Q*slow.numerator//slow.denominator));v=F(1,2**(Q*gamma.numerator//gamma.denominator))
                check(v**exponent.denominator==u**exponent.numerator and u*u<v<u,'true_cusp_between_linear_and_quadratic')
    for n in (3,5,7,9):
        rng=np.random.default_rng(128+n)
        g=rng.normal(size=n)+1j*rng.normal(size=n);g/=np.linalg.norm(g);I=np.eye(n);c=np.exp(2j*np.pi/n)
        rows=[np.roll(g,a)*c**(b*np.arange(n)) for a,b in product(range(n),repeat=2)]
        for R in [1,2,3]:
            A=rng.normal(size=(n,R))+1j*rng.normal(size=(n,R));rho=A@A.conj().T;rho/=rho.trace()
            h=[float((x.conj()@rho@x).real/n) for x in rows]
            check(abs(sum(h)-1)<1e-12 and max(h)<1/n+1e-12,'actual_weyl_tight_frame_marginal_point_cap')
            keep=[i for i,(a,b) in enumerate(product(range(n),repeat=2)) if a*a+b*b<=R]
            check(sum(h[i] for i in keep)<=len(keep)/n+1e-12,'positive_static_disk_probability_no_hidden_conditioning')
    # Two-sided finite-time linear no-wrap implication and one-sided failure, explicit nonwrapping lifts.
    for d in (2,3,7):
        for T in (2,4,8):
            for i,j in product(range(-4,5),repeat=2):
                U=F(i,8*d**T);V=F(j,8*d**T);times=range(-T,T+1)
                H=lambda s:(U*F(d)**s,V*F(d)**(-s))
                if all(max(map(abs,H(t)))<=1 for t in times):
                    check(max(abs(U),abs(V))<=F(1,d**T),'two_sided_linear_fast_component_bound')
            check(all(F(1,2)*F(d)**(-t)<=1 for t in range(T+1)) and F(1,2)>F(1,d**T),'one_sided_test_does_not_squeeze_both_endpoints')

if __name__=='__main__':
    A,d=house((1,2,-1));B,e=house((2,1,-1));tw=[[roots[(i*i)%3] if i==j else Z for j in range(3)] for i in range(3)];U=mats(A,mats(tw,B))
    U=[[mul(U[i][j],roots[(i+j*j)%3]) for j in range(3)] for i in range(3)]
    H=[[I,I],[I,(-1,0)]]
    for V,ms in [(U,[5,6,7]),(H,[6,8,10])]:
        for m in ms:
            for S in {(0,), (0,1),(0,2),(0,3),(1,3,m-1)}:test_record(len(V),V,m,S)
    test_cusp()
    print(json.dumps({'status':'PASS','checks':dict(sorted(stats.items())),'scope':'complete record factorization for exact synthetic unitaries; separate finite native-frame/cusp analogues, not a proof of asymptotic dynamics'},sort_keys=True))
