#!/usr/bin/env python3
"""Independent Wick/once-counted/marked cyclic path replay. Python + mpmath."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from fractions import Fraction
from itertools import product, permutations, combinations
from math import factorial, prod, comb
import json
import mpmath as mp

Z0,Z1=(0,0),(1,0)
def za(a,b): return a[0]+b[0],a[1]+b[1]
def zm(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
def zc(a): return a[0],-a[1]
def nadd(a,b):return a+b
def nmul(a,b):return a*b
def real(a):return a[0] if isinstance(a,tuple) else a.real

def do_check(U,m,exact=True,den=1):
    N=len(U); z=Z0 if exact else mp.mpc(0); one=Z1 if exact else mp.mpc(1)
    add,mul,conj=(za,zm,zc) if exact else (nadd,nmul,mp.conj)
    scale=lambda a,k: (a[0]*k,a[1]*k) if exact else a*k
    zeroerr=mp.mpf(0)
    def check(a,b):
        nonlocal zeroerr
        if exact:
            assert a==b,(a,b); return
        err=abs(a-b)
        zeroerr=max(zeroerr,err)
        assert err<mp.mpf("1e-158"),(a,b,err)
    def ssum(arr):
        a=z
        for b in arr:a=add(a,b)
        return a
    def tr_pow(A):
        K=[[one if i==j else z for j in range(N)] for i in range(N)]
        for _ in range(m):
            K=[[ssum(mul(K[i][h],A[h][j]) for h in range(N)) for j in range(N)] for i in range(N)]
        return ssum(K[i][i] for i in range(N))
    def printv(a):
        if exact:
            if a[1]:return [str(Fraction(a[0],den**(2*m))),str(Fraction(a[1],den**(2*m)))]
            return str(Fraction(a[0],den**(2*m)))
        return mp.nstr(a.real,32)
    pairs=list(combinations(range(m),2))
    ts=list(product(range(N), repeat=m))
    W={}; occ={}; nsum={}; marks={}
    for x in ts:
        a=one
        for i in range(m):
            a=mul(a,U[x[(i+1)%m]][x[i]])  # column = previous coordinate; row = next.
        W[x]=a
        n=tuple(x.count(i) for i in range(N))
        occ[x]=n; nsum[n]=add(nsum.get(n,z),a)
        marks[x]=[i for i,(l,r) in enumerate(pairs) if x[l]==x[r]]
    L=Ls=G=R=z
    for n,T in nsum.items():
        w=prod(factorial(k) for k in n); b=sum(comb(k,2) for k in n)
        e=mul(T,conj(T))
        L=add(L,e)
        if max(n)<=1: Ls=add(Ls,e)
        G=add(G,scale(e,w));R=add(R,scale(e,w*b))
    # Independent ordered-pair double sum: no orbit stabilizers or factorials.
    LL=LLs=z
    for x in ts:
        n=occ[x]
        for y in ts:
            if n==occ[y]:
                a=mul(W[x],conj(W[y])); LL=add(LL,a)
                if len(set(x))==m: LLs=add(LLs,a)
    check(L,LL);check(Ls,LLs)
    GP=RP=fw=bw=tt=z
    ranks=Counter(); group={}
    cs=lambda p: {tuple(sorted((p[i],p[(i+1)%m]))) for i in range(m)}
    ids=tuple(range(m)); edges=cs(ids)
    forward={tuple((i+r)%m for i in range(m)) for r in range(m)}
    backward={tuple((r-i)%m for i in range(m)) for r in range(m)}
    for pi in permutations(range(m)):
        d=len(edges-cs(pi))
        a=z; by_pair=[z]*len(pairs)
        for x in ts:
            y=tuple(x[i] for i in pi)
            val=mul(W[x],conj(W[y])); a=add(a,val)
            for h in marks[x]: by_pair[h]=add(by_pair[h],val)
        GP=add(GP,a);RP=add(RP,ssum(by_pair))
        ranks[d]+=1
        group[d]=add(group.get(d,z),a)
        if pi in forward:fw=add(fw,a)
        if pi in backward:bw=add(bw,a)
        if d==0:tt=add(tt,a)
    check(G,GP);check(R,RP)
    P=[[mul(v,conj(v)) for v in row] for row in U]
    B=[[mul(U[i][j],conj(U[j][i])) for j in range(N)] for i in range(N)]
    check(fw,scale(tr_pow(P),m));check(bw,scale(tr_pow(B),m))
    if m>=3:check(tt,add(fw,bw))
    else:check(tt,fw);check(fw,bw) # m=2: forward and reverse are the SAME rooted permutations.
    slack=lambda x: real(x)>=(-mp.mpf("1e-158") if not exact else 0)
    assert slack(add(G,scale(L,-1))) and slack(add(L,scale(Ls,-1)))
    assert slack(add(R,add(Ls,scale(G,-1))))
    assert slack(add(R,scale(add(L,scale(G,-1)),2))) # 2(G-L)<=R
    assert slack(add(R,scale(add(Ls,scale(L,-1)),2))) # 2(L-Lsimple)<=R
    quad=False
    if exact and m<=3:
        # Exact diagonal phase quadrature of order 4 (>m), evaluated directly.
        roots=[(1,0),(0,1),(-1,0),(0,-1)]
        total=z
        for t in product(range(4),repeat=N):
            T=ssum(mul(W[x],roots[sum(t[c] for c in x)%4]) for x in ts)
            total=add(total,mul(T,conj(T)))
        check(total,scale(L,4**N));quad=True
    return {"N":N,"m":m,"L":printv(L),"L_simple":printv(Ls),"G":printv(G),"R":printv(R),
            "d0_forward":printv(fw),"d0_reverse":printv(bw),"d0_union":printv(tt),
            "delta_by_d":{str(k):printv(group[k]) for k in sorted(group)},
            "rooted_permutation_counts_by_d":dict(sorted(ranks.items())),
            "exact_diagonal_phase_quadrature":quad,"max_abs_residual":"0" if exact else mp.nstr(zeroerr,7)}

def exact_controls():
    re=lambda X:[[(v,0) for v in r] for r in X]
    # Pure quaternion (2i+2j+k)/3; orthogonal, skew, diagonal zero.
    skew=re([[0,-2,-2,-1],[2,0,-1,2],[2,1,0,-2],[1,-2,2,0]])
    roots=[(1,0),(0,1),(-1,0),(0,-1)]
    f4=[[roots[(i*j)%4] for j in range(4)] for i in range(4)]
    shuffled=[f4[i] for i in (0,1,3,2)]
    out={}
    for title,U,den,clocks in [("symmetric_F4",f4,2,[2,3,4]),("row_shuffled_F4",shuffled,2,[4,5]),("skew_quaternion",skew,3,[3,4,5])]:
        for i in range(4):
            for j in range(4):
                t=Z0
                for k in range(4):t=za(t,zm(U[i][k],zc(U[j][k])))
                assert t==((den**2 if i==j else 0),0)
        out[title]=[do_check(U,m,den=den) for m in clocks]
    return out

def literal(N):
    inv2,inv8=pow(2,-1,N),pow(8,-1,N); tau=mp.mpf(10)**-80
    omega=mp.exp(2j*mp.pi/N)
    expa=mp.mpc(-3,4)/5 # e^{i alpha}; plus displacement has e^{-i alpha}.
    def r(q):
        return (1-mp.cos(14*mp.pi*q))*(1+mp.cos(2*mp.pi*q))
    M=mp.matrix(N); A=mp.matrix(N)
    for x in range(N):
        q=mp.mpf(x)/N
        A[x,x]=mp.cos(14*mp.pi*q)+r(q)*(mp.mpf(1)/10+mp.sin(2*mp.pi*q)/100)-mp.mpf(1)/10
        for l in [-1,1]:
            qmid=mp.mpf((x+inv2*l)%N)/N
            A[x,(x+l)%N]=r(qmid)*(mp.conj(expa) if l==1 else expa)/200
        for y in range(N):
            M[x,y]=omega**((-inv8*(3*x*x-2*x*y+3*y*y))%N)/mp.sqrt(N)
    assert mp.norm(A-A.H)<mp.mpf("1e-178")
    U=mp.expm(1j*tau*N*A)*M
    assert mp.norm(U*U.H-mp.eye(N))<mp.mpf("1e-175")
    return [[U[i,j] for j in range(N)] for i in range(N)], mp.norm(U-M)

def main():
    mp.mp.dps=190
    out={"clock_note":"finite algebraic checks, never m~N asymptotic evidence",
         "exact_denominator_policy":"Gaussian integers throughout; displayed powers divide by den^(2m)",
         "exact":exact_controls(),"literal_190dps":{}}
    for N,ms in [(3,[3,4]),(5,[4])]:
        U,change=literal(N)
        out["literal_190dps"][str(N)]={"frobenius_U_minus_M":mp.nstr(change,28),"runs":[do_check(U,m,False) for m in ms]}
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":
    main()
