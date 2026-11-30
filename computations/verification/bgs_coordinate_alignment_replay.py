#!/usr/bin/env python3
"""Exact finite BGS coordinate-alignment regressions.

Standard library only, all calculations are rational or integer, RNG seeds fixed.
This does not check the actual quantum input, asymptotic estimates, or Lean.
All checks remain active under python -O.
"""
from math import gcd, lcm
import json
from fractions import Fraction as F
from itertools import product
from random import Random

def check(cond, message):
    if not cond: raise RuntimeError(message)

def runs(f):
    m=len(f)
    ans=[]
    for i,a in enumerate(f):
        if a is not None and (f[(i-1)%m] is None or a!=(f[(i-1)%m]+1)%m):
            L=[i]
            while (u:=(L[-1]+1)%m)!=i and f[u] is not None and f[u]==(f[L[-1]]+1)%m:
                L.append(u)
            ans.append(L)
    return ans

def eligible(x,y,f,Q,R,ell):
    rr=runs(f)
    return (1<=len(rr)<=R and f.count(None)<=Q and
            all(j is None or x[i]==y[j] for i,j in enumerate(f)) and
            all(len(L)<ell or x[(L[-1]+1)%len(x)]!=y[(f[L[-1]]+1)%len(x)] for L in rr))

def pinned_maps(x,y,pins,Q,R,ell):
    m=len(x); f=[pins.get(i) for i in range(m)]
    busy=set(pins.values()); todo=[i for i in range(m) if i not in pins]
    ans=set()
    def rec(k,h):
        if k==len(todo):
            if eligible(x,y,f,Q,R,ell):ans.add(tuple(f))
            return
        i=todo[k]
        if h<Q:rec(k+1,h+1)
        for j in range(m):
            if j not in busy and x[i]==y[j]:
                f[i]=j;busy.add(j);rec(k+1,h);busy.remove(j);f[i]=None
    rec(0,0)
    return ans

def verify_mask():
    # Two common blocks in different order, two unmatched on both sides.
    f=(5,6,7,None,0,1,2,3,None,9)
    m=len(f); Q,R,ell=2,10,2
    copied=(0,1,2,4,5,6,7)
    pins={i:f[i] for i in copied}
    free=(1,2,5,6,7)
    x0=[0]*m; y0=[0]*m
    x0[0]=1;x0[4]=1;x0[9]=3
    x0[3]=3;x0[8]=0;y0[4]=2;y0[8]=0
    for i,j in enumerate(f):
        if j is not None:y0[j]=x0[i]
    expect=pinned_maps(x0,y0,pins,Q,R,ell)
    check(f in expect and len(expect)>1,'expected a genuinely nonconstant denominator')
    n=4;v=(1,2,3,4)
    U=[[F(i==j)-F(v[i]*v[j],15) for j in range(n)] for i in range(n)]
    P=[[u*u for u in row] for row in U]
    def scalar(w):
        z=F(1)
        for i in range(m):z*=U[w[i]][w[(i+1)%m]]
        return z
    total=F(0); test=0
    for labels in product(range(n),repeat=len(free)):
        x=x0.copy();y=y0.copy()
        for i,j in zip(free,labels):x[i]=y[f[i]]=j
        got=pinned_maps(x,y,pins,Q,R,ell)
        check(got==expect,'tail label interferes with cutoff mask')
        total+=scalar(x)*scalar(y)/len(got)
        test+=1
    A=F(0);B=F(0)
    for r,s in product(range(n),repeat=2):
        A+=P[x0[0]][r]*P[r][s]*U[s][x0[3]]*U[s][y0[8]]
    for r,s,t in product(range(n),repeat=3):
        B+=P[x0[4]][r]*P[r][s]*P[s][t]*U[t][x0[8]]*U[t][y0[4]]
    exterior=(U[x0[3]][x0[4]]*U[x0[8]][x0[9]]*U[x0[9]][x0[0]]*
              U[y0[4]][y0[5]]*U[y0[8]][y0[9]]*U[y0[9]][y0[0]])
    check(total==A*B*exterior/len(expect) and total!=0,'signed tail identity')
    return test,len(expect),bool(total)

def verify_hamming():
    rng=Random(2979)
    n=19;tests=unequal=0
    for _ in range(3000):
        x=[rng.randrange(6) for _ in range(n)];y=x.copy()
        for i in rng.sample(range(n),rng.randrange(1,6)):y[i]=(x[i]+1)%6
        d=rng.randrange(n);y=y[d:]+y[:d]
        f=tuple((i-d)%n if x[i]==y[(i-d)%n] else None for i in range(n))
        check(eligible(x,y,f,5,5,1),'mismatches not covered')
        tests+=1;unequal+=sorted(x)!=sorted(y)
    return tests,unequal

def matmul(A,B):
    return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]

def kernel(n):
    # Rational non-symmetric orthogonal matrix, permutation of the rows of a Householder.
    vv=list(range(1,n+1));norm=sum(v*v for v in vv)
    h=[[F(i==j)-F(2*vv[i]*vv[j],norm) for j in range(n)] for i in range(n)]
    return h[1:]+h[:1]

def check_dense_F():
    n=4;U=kernel(n);powers=[[[F(i==j) for j in range(n)] for i in range(n)]]
    for _ in range(8):powers.append(matmul(powers[-1],U))
    T=[[[z*z for z in r] for r in A] for A in powers];P=T[1]
    count=0;nonzero=0
    for h in range(1,8):
        X=matmul(P,T[h]);Y=matmul(T[h],P);Z=matmul(matmul(P,T[h-1]),P)
        A=[[sum(U[b][u]*U[b][v]*powers[h-1][u][l]*powers[h-1][v][k]*U[l][a]*U[k][a]
                for u,v,l,k in product(range(n),repeat=4) if u!=v and l!=k)
              for a in range(n)] for b in range(n)]
        for b,a in product(range(n),repeat=2):
            check(A[b][a]==T[h+1][b][a]-X[b][a]-Y[b][a]+Z[b][a],'F_h IE formula')
            nonzero+=A[b][a]!=0;count+=1
        check(all(sum(row)==0 for row in A) and all(sum(col)==0 for col in zip(*A)),'doubly stochastic cancellation')
        if h==1:check(A==[[T[2][b][a]-matmul(P,P)[b][a] for a in range(n)] for b in range(n)],'h=1')
    return count,nonzero

def check_ranks():
    rng=Random(74455); total=0; sharp=0
    for m in range(5,100):
        for _ in range(120):
            hf,hg=(rng.randrange(1,(m+1)//2) for j in range(2))
            a,b=(rng.randrange(m) for j in range(2));delta=rng.randrange(1,m)
            # Merge under f offset zero, give unmatched targets independent labels.
            mf={(a+i)%m for i in range(m-hf)}
            mg={(b+i)%m for i in range(m-hg)}
            roots=list(range(2*m))
            def identify(j):return j if j in mf else j+m
            def find(i):
                while roots[i]!=i: i,roots[i]=roots[i],roots[roots[i]]
                return i
            rank=0
            for i in mg:
                j=identify((i+delta)%m); check(i!=j,'trivial edge')
                u,v=find(i),find(j)
                if u!=v:roots[u]=v;rank+=1
            t=gcd(m,delta)
            check(rank>=m-max(hg,t),'omitted cosets rank')
            check(rank*(m//t)>=(m-hg)*(m//t-1),'high-order rank')
            total+=1;sharp+=rank==m-max(hg,t)
    return total,sharp

def check_folding():
    n=2;U=kernel(n);rng=Random(29998)
    count=0;nonzero=0;compress_controls=0
    for t,L in [(2,3),(3,2),(2,4)]:
        m=t*L; shifts=[0,L] if t==2 else [0,L,2*L]; cutsets=list(range(m));Z=list(product(range(n),repeat=m))
        def weight(x):
            out=F(1)
            for i in range(m):out*=U[x[i]][x[(i+1)%m]]
            return out
        weights={x:weight(x) for x in Z}
        for _ in range(8):
            xx,yy=(rng.choice(Z) for j in range(2))
            pats={d:tuple(xx[i]==yy[(i+d)%m] for i in range(m)) for d in shifts}
            brute=sum(weights[x]*weights[y] for x in Z for y in Z
                      if all((x[i]==y[(i+d)%m])==pats[d][i] for i in cutsets for d in shifts))
            states=[]
            for r in range(L):
                states.append([a for a in product(range(n),repeat=2*t)
                              if all((a[j]==a[t+(j+d//L)%t])==pats[d][r+j*L] for j in range(t) for d in shifts)])
            folded=F(0)
            for words in product(*states):
                aa=F(1)
                for r,a in enumerate(words):
                    bb=words[(r+1)%L]
                    for side in (0,t):
                        for j in range(t):
                            aa*=U[a[side+j]][bb[side+(j+(r==L-1))%t]]
                folded+=aa
            check(folded==brute,'non-exact folded lanes or closure')
            count+=1;nonzero+=brute!=0
        for size in range(2,2*t+1):
            ub=max(z*z for row in U for z in row)
            check(ub<=1,"unitary entry normalization")
            for row in list(U)+list(zip(*U)):
                r=sum(abs(z)**size for z in row)
                check(r*r<=ub**(size-2),'replica Schur bound')
                compress_controls+=1
    return count,nonzero,compress_controls


def subgroupcheck():
    cases=0
    for m in range(3,91):
        for k in range(2,12):
            low=[d for d in range(m) if m//gcd(m,d)<=k]
            degree=gcd(m,*low)
            size=m//degree
            check(lcm(*range(1,k+1))%size==0,'low-order subgroup size')
            check(all(m//gcd(m,d)>k for d in range(m) if d%degree), 'low-order coset separation')
            cases+=1
    return cases

def once_counted_dense_check():
    m=5;n=2;h0=2;U=kernel(n);words=list(product(range(n),repeat=m))
    def weight(x):
        ans=F(1)
        for i in range(m):ans*=U[x[i]][x[(i+1)%m]]
        return ans
    ww={x:weight(x) for x in words}
    count=ambiguous=rotations=0
    sums=[F(0) for _ in range(5)]
    for x,y in product(words,repeat=2):
        flags=[[x[i]==y[(i+d)%m] for i in range(m)] for d in range(m)]
        marked=0
        for f in flags:
            for i in range(m):
                if f[(i-1)%m] or not f[i]:continue
                length=0
                while length<m and f[(i+length)%m]:length+=1
                marked+=length>=m-h0
        rot=any(all(f) for f in flags)
        once=not rot and any(any(all(f[(i+j)%m] for j in range(m-h0)) for i in range(m))
                             for f in flags)
        check(once==(not rot and marked!=0),'maximal run membership')
        w=ww[x]*ww[y]
        sums[0]+=marked*w;sums[1]+=once*w
        sums[2]+=(0 if rot else max(0,marked-1))*w;sums[3]+=(marked if rot else 0)*w
        sums[4]+=not rot and marked>1
        count+=1;ambiguous+=not rot and marked>1;rotations+=rot and marked>0
    check(sums[0]==sums[1]+sums[2]+sums[3],'once-counted and marked correction')
    check(ambiguous>0 and rotations>0,'missing ambiguity control')
    return [count,ambiguous,rotations]

def main():
    result={
        'arithmetic':'standard-library exact Fraction and integer',
        'hamming_controls_and_unequal_census':verify_hamming(),
        'sparse_mask_assignments_witnesses_nonzero':verify_mask(),
        'dense_F_entries_and_nonzero':check_dense_F(),
        'dense_rank_controls_and_sharp_instances':check_ranks(),
        'dense_rooted_pairs_ambiguous_nonrotations_marked_rotations':once_counted_dense_check(),
        'folded_intersections_nonzero_and_Schur_controls':check_folding(),
        'subgroup_and_coset_controls':subgroupcheck(),
    }
    print(json.dumps(result,sort_keys=True,indent=2))

if __name__=='__main__':
    main()
