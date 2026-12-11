#!/usr/bin/env python3
"""Independent exact finite checks of the literal Weyl insertion/deck algebra.

Uses native matrix entries and integer arithmetic in the negacyclic polynomial
ring Y^(2N) = -1, with Y the primitive 4N-th root. Does not claim an asymptotic trace estimate.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import argparse
import hashlib
import json
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path


T = (3, 2, 4, 3)
I = (1, 0, 0, 1)
ZERO = (0, 0)
R4 = {0:4, -1:2, 1:2, -6:-1, 6:-1, -7:-2, 7:-2, -8:-1, 8:-1}

def coefficients():
    ans = {}
    for k,l in product(range(-9,10), (-1,0,1)):
        r = R4.get(k,0)
        if l:
            s = (1 if k % 2 == 0 else -1)*r
            g = (-3*s, -4*l*s)
        else:
            g = (2000*(abs(k)==7)+100*r-400*(k==0),
                 -5*(R4.get(k-1,0)-R4.get(k+1,0)))
        if g != ZERO:
            ans[k,l] = g
    return ans

G = coefficients()
assert len(G)==32 and G[0,1]==(-12,-16)

def add(v,w):
    return v[0]+w[0],v[1]+w[1]

def sub(v,w):
    return v[0]-w[0],v[1]-w[1]

def scale(n,v):
    return n*v[0],n*v[1]

def act(t,v):
    a,b,c,d=t
    return a*v[0]+b*v[1],c*v[0]+d*v[1]

def mm(t,s):
    a,b,c,d=t
    e,f,g,h=s
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h

@lru_cache(maxsize=None)
def power(m):
    if not m:
        return I
    p=power(m//2)
    q=mm(p,p)
    return mm(T,q) if m%2 else q

def minus_i(t):
    return t[0]-1,t[1],t[2],t[3]-1

def det(t):
    return t[0]*t[3]-t[1]*t[2]

def solve(t,w):
    """Integer n with t*n=-w, or None, by the exact adjugate."""
    a,b,c,d=t
    q=det(t)
    assert q!=0
    x,y=-d*w[0]+b*w[1],c*w[0]-a*w[1]
    if x%q or y%q:
        return None
    n=x//q,y//q
    assert add(act(t,n),w)==ZERO
    return n

def wedge(v,w):
    return v[0]*w[1]-v[1]*w[0]

def eps(N,v,n):
    return (-1)**((v[0]*n[1]+v[1]*n[0]+N*n[0]*n[1])%2)

def wx(N,v,j):
    """Exponent mod 2N of W_v at row j, column j+v_c."""
    k,c=v
    return (2*k*j+k*c)%(2*N)

def mx(N,j,l):
    """Exponent mod 2N of sqrt(N)*M at row j and column l."""
    return 2*((-pow(8,-1,N)*(3*j*j-2*j*l+3*l*l))%N)

def mon(L,entries):
    res=Counter()
    for e,a in entries:
        i=e%L
        if i>=L//2:
            i-=L//2
            a=-a
        res[i]+=a
    return {i:a for i,a in res.items() if a}

def p_mul(L,p,q):
    return mon(L,((i+j,a*b) for i,a in p.items() for j,b in q.items()))

def p_shift(L,p,e,s=1):
    return mon(L,((i+e,s*a) for i,a in p.items()))

def p_conj(L,p):
    return mon(L,((-i,a) for i,a in p.items()))

def insertion(N,a,v):
    """4000 times the exact iN[hat g_a W_a,W_v] scalar, root Y of order 4N."""
    L=4*N
    d=wedge(a,v)
    x,y=G[a]
    return p_mul(L,mon(L,((N,N*x),(2*N,N*y))),
                 mon(L,((-2*d,1),(2*d,-1))))

def insertion_entries(N,a,v,j):
    """Same coefficient recovered directly from three native sparse matrices."""
    L=4*N
    av=add(a,v)
    col1=(j+a[1])%N
    col2=(j+v[1])%N
    exp_out=wx(N,av,j)
    p=wx(N,a,j)+wx(N,v,col1)-exp_out
    q=wx(N,v,j)+wx(N,a,col2)-exp_out
    x,y=G[a]
    return p_mul(L,mon(L,((N,N*x),(2*N,N*y))),mon(L,((2*p,1),(2*q,-1))))

def matrix_checks(N):
    counts=Counter()
    reps=range(-N//2+1,N//2+1)
    for k,c in product(reps,repeat=2):
        v=k,c
        for n in ((0,0),(1,0),(0,1),(1,-1),(-3,2)):
            lifted=add(v,scale(N,n))
            Tv=act(T,lifted)
            for j in range(N):
                assert (wx(N,lifted,j)-wx(N,v,j))%(2*N)==(N if eps(N,v,n)<0 else 0)
                for l in range(N):
                    # (M W)_jl = (W_Tv M)_jl, checked directly as ordinary-half integer phases.
                    a=(l-lifted[1])%N
                    b=(j+Tv[1])%N
                    assert (mx(N,j,a)+wx(N,lifted,a)-wx(N,Tv,j)-mx(N,b,l))%(2*N)==0
                    counts["native_metaplectic_entries"]+=1
                counts["native_rebase_entries"]+=1
        for a in G:
            p=insertion(N,a,v)
            d=wedge(a,v)
            assert bool(p)==(d%N!=0)
            for j in (0,N//2,N-1):
                assert p==insertion_entries(N,a,v,j)
                counts["native_commutator_entries"]+=1
            q=insertion(N,scale(-1,a),scale(-1,v))
            assert q==p_conj(4*N,p)
            counts["adjoint_insertion_pairs"]+=1
            vv=add(v,a)
            if (v[0]%N,v[1]%N)==ZERO or (vv[0]%N,vv[1]%N)==ZERO:
                assert not p
                counts["zero_commutators_at_identity"]+=1
    return dict(counts)

def lift_walk(start,steps):
    v=start
    atoms=[]
    for j,kicks in enumerate(steps,1):
        v=act(T,v)
        for a in kicks:
            atoms.append((j,a,v))
            v=add(v,a)
    return v,atoms

def amp(N,atoms):
    p={0:1}
    for _,a,v in atoms:
        p=p_mul(4*N,p,insertion(N,a,v))
        if not p:
            break
    return p

def deck_walk(N,x,steps,n,counts):
    m=len(steps)
    tm=power(m)
    D=minus_i(tm)
    assert det(tm)==1 and det(D)==2-tm[0]-tm[3]<0
    y,atoms=lift_walk(x,steps)
    xx=add(x,scale(N,n))
    yy,atoms2=lift_walk(xx,steps)
    assert yy==add(y,scale(N,act(tm,n)))
    assert len(atoms)==len(atoms2)
    alive=True
    for (j,a,v),(jj,aa,vv) in zip(atoms,atoms2):
        assert (j,a)==(jj,aa)
        delta=act(power(j),n)
        assert vv==add(v,scale(N,delta))
        q=wedge(a,v)
        qq=wedge(a,vv)
        assert qq==q+N*wedge(a,delta)
        assert eps(N,add(v,a),delta)*eps(N,v,delta)==(-1)**(wedge(a,delta)%2)
        alive &= q%N!=0
        counts["lifted_insertion_checks"]+=1
    if alive and tuple(t%N for t in x)!=ZERO:
        assert tuple(t%N for t in y)!=ZERO
        counts["nonzero_nonidentity_never_end_identity"]+=1
    elif tuple(t%N for t in x)!=ZERO and tuple(t%N for t in y)==ZERO:
        assert not alive
        counts["candidate_identity_landings_killed"]+=1
    counts["indexed_paths"]+=1
    delta=sub(y,x)
    if any(t%N for t in delta):
        assert any(t%N for t in sub(yy,xx))
        return
    w=tuple(t//N for t in delta)
    ww=tuple(t//N for t in sub(yy,xx))
    assert ww==add(w,act(D,n))
    sol=solve(D,w)
    sol2=solve(D,ww)
    if sol is None:
        assert sol2 is None
        counts["closed_nonnull_deck_class"]+=1
    else:
        assert sol2==sub(sol,n)
        alt=add(x,scale(N,sol))
        end,_=lift_walk(alt,steps)
        assert end==alt
        assert det(D)!=0  # its kernel over the rationals, hence over the integers, is zero
        counts["closed_null_deck_class_unique_integer_lift"]+=1
    counts["closed_paths"]+=1
    if alive:
        assert amp(N,atoms)  # all factors good here, also checked cyclotomically for witnesses
        p=p_shift(4*N,amp(N,atoms),0,eps(N,x,w))
        pp=p_shift(4*N,amp(N,atoms2),0,eps(N,xx,ww))
        assert p==pp
        negsteps=tuple(tuple(scale(-1,a) for a in v) for v in steps)
        ny,negatoms=lift_walk(scale(-1,x),negsteps)
        assert ny==scale(-1,y)
        np=p_shift(4*N,amp(N,negatoms),0,eps(N,scale(-1,x),scale(-1,w)))
        assert np==p_conj(4*N,p)
        counts["closed_nonzero_exact_polynomial_rebase_and_adjoint"]+=1
    return w,sol

ATOMS=((0,1),(0,-1),(7,0),(-7,0),(1,1),(-1,-1),(1,0),(-1,0))
STEPS=((),)+tuple((a,) for a in ATOMS)+(((0,1),(0,1)),((0,-1),(0,-1)),((7,0),(0,1)))

def exhaustive(N,max_m):
    counts=Counter()
    for m in range(1,max_m+1):
        for j,steps in enumerate(product(STEPS,repeat=m)):
            for x in product(range(N),repeat=2):
                n=((j+2*x[0])%7-3,(j+3*x[1])%9-4)
                deck_walk(N,x,steps,n,counts)
    assert counts["closed_null_deck_class_unique_integer_lift"]>0
    assert counts["candidate_identity_landings_killed"]>0
    return dict(counts)

def divide_monic(p,q):
    p=list(p)
    ans=[0]*max(0,len(p)-len(q)+1)
    for i in range(len(p)-1,len(q)-2,-1):
        c=p[i]
        ans[i-len(q)+1]=c
        for j,v in enumerate(q):
            p[i-len(q)+1+j]-=c*v
    return ans,p[:len(q)-1]

@lru_cache(maxsize=None)
def cyclo(n):
    p=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            p,r=divide_monic(p,cyclo(d))
            assert not any(r)
    return p

def exact_root_coeff(N,p):
    q=[p.get(i,0) for i in range(4*N)]
    _,r=divide_monic(q,cyclo(4*N))
    return {i:a for i,a in enumerate(r) if a}

def witnesses():
    ans=[]
    for N in (3,5,7,9,15,21):
        # Actual tilted two-kick return: v=(-1,1), each (0,1) insertion has determinant 1.
        x=(-1,1)
        steps=(((0,1),(0,1)),)
        y,atoms=lift_walk(x,steps)
        assert y==x and all(wedge(a,v)==1 for _,a,v in atoms)
        n=(2,-3)
        vv,nn=deck_walk(N,x,steps,n,Counter())
        assert vv==nn==ZERO
        ww,nn=deck_walk(N,add(x,scale(N,n)),steps,(-3,1),Counter())
        assert ww==act(minus_i(T),n) and ww!=ZERO and nn==scale(-1,n)
        # Compare actual coefficient to the square of a separately directly computed native entry.
        v=act(T,x)
        direct=insertion_entries(N,(0,1),v,1)
        p=amp(N,atoms)
        assert p==p_mul(4*N,direct,direct)
        red=exact_root_coeff(N,p)
        assert red
        # The e^(iNtA) one-step Taylor term divides this indexed coefficient
        # by 4000^2 and 2!, with the drift as already included.
        ans.append(dict(N=N,rebased_winding=ww,unique_lift_correction=nn,
                        root_order=4*N,taylor_coefficient_numerator=red,
                        taylor_coefficient_denominator=4000**2*2))
    return ans

def long_powers():
    clocks=(1,2,4,8,16,32,64,128,256,512)
    checks=Counter()
    for N in (3,5,7,9,15,21):
        p=I
        order=0
        while True:
            p=tuple(k%N for k in mm(T,p))
            order+=1
            if p==I:
                break
            assert order<=N**4
        for m in clocks:
            tm=power(m)
            assert det(tm)==1 and det(minus_i(tm))==2-tm[0]-tm[3]<0
            # Repeated actual zero-winding witness, all two insertions nonzero.
            n=(m+1,-2*m-3)
            x=add((-1,1),scale(N,n))
            y=add((-1,1),scale(N,act(tm,n)))
            yw,_=lift_walk(x,(((0,1),(0,1)),)*m)
            assert yw==y and solve(minus_i(tm),tuple(t//N for t in sub(y,x)))==scale(-1,n)
            checks["long_null_windings"]+=1
            # Bare nonidentity closed mod N is never null.
            q=m*order
            tm2=power(q)
            b=(1,0)
            delta=sub(act(tm2,b),b)
            assert all(t%N==0 for t in delta)
            assert solve(minus_i(tm2),tuple(t//N for t in delta)) is None
            checks["long_nonnull_bare_windings"]+=1
            checks["maximum_clock"]=max(checks["maximum_clock"],q)
    return dict(checks)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out",type=Path)
    args=parser.parse_args()
    cases=[]
    totals=Counter()
    for N,m in ((3,3),(5,3),(7,3),(9,2),(15,2)):
        matrix=matrix_checks(N)
        paths=exhaustive(N,m)
        totals.update(matrix)
        totals.update(paths)
        cases.append(dict(N=N,max_exhaustive_clock=m,matrix=matrix,paths=paths))
    rec=dict(status="pass",scope="exact finite indexed insertion/deck identities only",
             verifier_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             actual_kick_modes=len(G),finite_cases=cases,finite_totals=dict(totals),
             exact_native_witnesses=witnesses(),long_powers=long_powers())
    data=json.dumps(rec,sort_keys=True,indent=2)+"\n"
    if args.out:
        args.out.write_text(data,encoding="utf-8")
    print(data,end="")

if __name__=="__main__":
    main()
