#!/usr/bin/env python3
"""Exact finite group-ring controls for the sliding-window argument.

At tau=0: the scalar N^(-m/2) is common to all length-m paths. Work
before evaluation X=exp(2*pi*i/N) in Z[X]/(X^N-1). This checks the
matrix identities, not the nonlinear large-N damping estimate.
"""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import ceil
import json


def need(v, msg):
    if not v:
        raise ArithmeticError(msg)


def add(d, p, a=1):
    for k, v in p.items():
        w = d.get(k, 0) + a*v
        if w:
            d[k] = w
        elif k in d:
            del d[k]


def mul(P, Q, N):
    ans = {}
    starts = defaultdict(list)
    for (v, i, b), z in Q.items():
        starts[v].append((i,b,z))
    for (o, v, a), w in P.items():
        for i,b,z in starts[v]:
            k=(o,i,(a+b)%N)
            ans[k] = ans.get(k,0)+w*z
    return {k:z for k,z in ans.items() if z}


def sets(mask):
    return [i for i in range(mask.bit_length()) if (mask>>i)&1]


def subs(mask):
    s=mask
    while True:
        yield s
        if not s:
            break
        s=(s-1)&mask


def rank(n, edges):
    p=list(range(n))
    def root(i):
        while p[i]!=i:
            i=p[i]
        return i
    j=0
    for a,b in edges:
        a,b=root(a),root(b)
        if a!=b:
            p[a]=b
            j+=1
    return j


def clumps(starts,r):
    cs=[]
    for s in starts:
        if not cs or s-cs[-1][-1]>r:
            cs.append([])
        cs[-1].append(s)
    return cs


def fixture(N,r,m,J,flavor):
    eights=pow(8,-1,N)
    q=lambda o,i: (-eights*(3*o*o-2*o*i+3*i*i))%N
    U={(o,i,q(o,i)):1 for o,i in product(range(N), repeat=2)}
    powers=[{(i,i,0):1 for i in range(N)}]
    for _ in range(m):
        powers.append(mul(U,powers[-1],N))
    w=m-r+1; allbits=(1<<w)-1
    tests=[]
    for i in range(m):
        for l in range(i+1,min(m,i+r)+1):
            gs={0} if flavor==0 else {((l+i+1)*(i+1))%N}
            if flavor>=1 and (2*i+l)%4==0:
                gs.add((l-i+2)%N)
            for b in sorted(gs):tests.append((i,l,b))
    # A window can omit arbitrary prespecified envelope tests.
    local=[]
    for s in range(w):
        ats=[(idx,i-s,l-s,b) for idx,(i,l,b) in enumerate(tests)
             if s<=i<l<=s+r and (flavor!=2 or (idx+s)%5!=1)]
        tab={}
        for xx in product(range(N),repeat=r+1):
            on=[(idx,i,l) for idx,i,l,b in ats if (xx[l]-xx[i])%N==b]
            tab[xx] = sum(1<<idx for idx,i,l in on) if rank(r+1,[(i,l) for idx,i,l in on])>J else 0
        local.append(tab)
    @lru_cache(maxsize=None)
    def histories(a,b):
        d={}
        for xx in product(range(N),repeat=b-a+1):
            rec=tuple(local[s][xx[s-a:s-a+r+1]] for s in range(a,b-r+1))
            coeff=d.setdefault(rec,{})
            key=(xx[-1],xx[0],sum(q(xx[i+1],xx[i]) for i in range(b-a))%N)
            coeff[key]=coeff.get(key,0)+1
        return d
    allhist=histories(0,m)
    directmask={}
    for rec,v in allhist.items():
        bad=sum(1<<s for s,x in enumerate(rec) if x)
        add(directmask.setdefault(bad,{}),v)
    def project(his,start,required,tagged):
        ans={}
        for rec,v in his.items():
            if all(rec[s-start] for s in required):
                tag=tuple(rec[s-start] for s in tagged)
                add(ans.setdefault(tag,{}),v)
        return ans
    @lru_cache(maxsize=None)
    def clump_kernel(c,a):
        lo,hi=c[0],c[-1]+r
        return project(histories(lo,hi),lo,c,a)
    def factor(C,A):
        cur={():powers[0]}
        t=0
        for cs in clumps(sets(C),r):
            lo,hi=cs[0],cs[-1]+r
            cur={k:mul(powers[lo-t],v,N) for k,v in cur.items()}
            nxt=clump_kernel(tuple(cs),tuple(s for s in cs if A>>s&1))
            cur={ka+kb:mul(vb,va,N) for ka,va in cur.items() for kb,vb in nxt.items()}
            t=hi
        return {k:p for k,v in cur.items() if (p:=mul(powers[m-t],v,N))}
    # All restrictions on the bad-window bits, including all cross-boundary subsets.
    allrequired={}
    for C in range(1<<w):
        got=factor(C,0).get((),{})
        expected={}
        for E,v in directmask.items():
            if E&C==C:add(expected,v)
        need(got==expected,'separated-clump matrix identity')
        allrequired[C]=got
    for A in range(1<<w):
        out={}
        for X in subs(allbits^A):
            add(out,allrequired[A|X],(-1)**X.bit_count())
        need(out==directmask.get(A,{}),'full bad-mask inversion')
    # Decorated inclusion-exclusion for selected A, checking *every* C above
    # those A and every tuple of actual local flats, not just a scalar count.
    selA={1,1<<(w-1),allbits, (1<<0)|(1<<(w-1))}
    if w>=3:selA.add(3);selA.add(5)
    decorated=0; mixed_clumps=0; decorated_tag_count=0
    for A in sorted(selA):
        pushed={}
        for X in subs(allbits^A):
            C=A|X; ci=sets(C); ai=sets(A)
            expected=project(allhist,0,ci,ai)
            got=factor(C,A)
            need(got==expected,'decorated independent clump product')
            for k,v in got.items():
                add(pushed.setdefault(k,{}),v,(-1)**X.bit_count())
            decorated+=1; decorated_tag_count+=len(expected)
            if len(clumps(ci,r))>=2:
                mixed_clumps+=1
        pushed={k:v for k,v in pushed.items() if v}
        exact={tuple(rec[s] for s in sets(A)):v for rec,v in allhist.items()
               if sum(1<<s for s,b in enumerate(rec) if b)==A}
        need(pushed==exact,'decorated exact record inversion')
    return {'N':N,'r':r,'m':m,'J':J,'tests':len(tests),'native_paths':N**(m+1),
            'decorated_full_records':len(allhist),'exact_masks':len(directmask),
            'all_boolean_subsets_checked':1<<w,'decorated_inversions_C_A':decorated,
            'decorated_nonzero_tuple_checks':decorated_tag_count,'disconnected_C_A_checks':mixed_clumps}


def geometry():
    counts=0;sharp=0;dens=0;allh=0
    for r in range(1,8):
        for m in range(r,r+10):
            for mask in range(1,1<<(m-r+1)):
                for cs in clumps(sets(mask),r):
                    z=[]
                    for s in cs:
                        if not z or s>z[-1]+r:z.append(s)
                    need(cs[-1]+r-cs[0]<=2*r*len(z),'one-sided span packing')
                    for s in cs:need(any(t<=s<=t+r for t in z),'greedy cover')
                    counts+=1
    for r in range(3,29):
        for J in range(r-1):
            u=r-J-1;L=u+r
            p=[0 if u<=i<=r else i+1 for i in range(L+1)]
            for a,b in ((0,r),(u,L),(0,L)):
                need(b-a+1-len(set(p[a:b+1])) == J+1,'optimal rank inflation example')
            sharp+=1
    for r,m,N,J in ((3,7,3,1),(4,7,3,2),(2,6,3,1)):
        for p in product(range(N),repeat=m+1):
            if any(r+1-len(set(p[i:i+r+1]))>J for i in range(m-r+1)):continue
            for h in range(1,r+1):
                active={v for i in range(m) for j in range(i+1,min(m,i+h)+1)
                        if p[i]==p[j] for v in (i,j)}
                need(len(active)<=2*J*ceil(m/(r-h+1)),'global lag-batch density')
                allh+=1
            dens+=1
    for r in range(2,50):
        m=3*r;p=[i%r for i in range(m+1)]
        need(all(r+1-len(set(p[i:i+r+1]))==1 for i in range(m-r+1)),'short window rank one')
        need(all(any(p[i]==p[j] and abs(i-j)==r for j in range(m+1)) for i in range(m+1)),'dense lag r')
    return {'connected_family_packings':counts,'asymptotically_sharp_half_examples':sharp,
            'all_good_records_for_density':dens,'lag_density_checks':allh,'dense_at_terminal_lag_examples':48}


def main():
    fs=[fixture(*p) for p in ((3,2,7,1,1),(5,2,5,0,2),(9,2,3,0,1),(3,1,7,0,1),(3,3,6,1,0))]
    ans={'exact_native_bare_groupring_checks':fs,'exact_geometry':geometry(),
       'scope':'tau=0 exact finite unnormalized coefficient controls; no numerical claim of asymptotic damping or fixed-kick spectral statistics'}
    print(json.dumps(ans,indent=2,sort_keys=True))
if __name__=='__main__':main()
