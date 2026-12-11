#!/usr/bin/env python3
"""Independent exhaustive outgoing-seam optimum, mixed cyclotomic bin and hybrid arc controls."""
from itertools import product,permutations
from functools import lru_cache
from collections import Counter,defaultdict
from fractions import Fraction as F
import random,json
def ck(v,s):
    if not v:raise ArithmeticError(s)
def cycles(s):
    left=set(range(len(s)));out=[]
    while left:
        i=min(left);ls=[]
        while i in left:ls.append(i);left.remove(i);i=s[i]
        out.append(tuple(ls))
    return out
def ty(s):return tuple(sorted(len(x) for x in cycles(s)))
def canonical(p):
    z=[];u=0
    for m in p:
        z+=list(range(u+1,u+m))+[u];u+=m
    return tuple(z)
def inverse(s):
    out=[0]*len(s)
    for i,j in enumerate(s):out[j]=i
    return tuple(out)
def parts(n,lo=1):
    if not n:yield ();return
    for a in range(lo,n+1):
        for r in parts(n-a,a):yield (a,)+r
def subsets(p):
    H=Counter(p);keys=sorted(H)
    for tt in product(*(range(1+H[k]) for k in keys)):
        a=tuple(z for z,n in zip(keys,tt) for _ in range(n));b=tuple(z for z,n in zip(keys,tt) for _ in range(H[z]-n))
        yield a,b
@lru_cache(None)
def optimum(p,q):
    if p==q:return 0
    out=len(p)+len(q)-1
    for a,b in subsets(p):
        if not a or a[0]!=p[0]:continue
        for c,d in subsets(q):
            if sum(a)!=sum(c):continue
            co=0 if len(a)==len(c)==1 else len(a)+len(c)-1
            if co<out:out=min(out,co+optimum(b,d))
    return out
tested=0;types=0;maxsave=0;maxseams=0
for m in range(1,9):
    pp=list(parts(m));allp=[(s,ty(s)) for s in permutations(range(m))]
    for p in pp:
        sp=canonical(p);op={q:m+1 for q in pp}
        for sm,k in allp:
            e=sum(u!=v for u,v in zip(sp,sm))
            if e<op[k]:op[k]=e
        tested+=len(allp)
        for q in pp:
            want=optimum(p,q);ck(want==op[q],'global balanced-block minimum versus every relabeling')
            types+=1;maxseams=max(maxseams,want);maxsave=max(maxsave,len(p)+len(q)-1-want)
def conjugate(s,p): # simultaneous relabeling, or individual topology
    t=[0]*len(s)
    for i,j in enumerate(s):t[p[i]]=p[j]
    return tuple(t)
def mixed(x,y,sp,sm,ip,im,i):
    return -6*(x[i]-y[i])+x[sp[i]]-y[sm[i]]+x[ip[i]]-y[im[i]]
def cyl(n):
    if n==3:return [1,1,1]
    if n==5:return [1]*5
    if n==7:return [1]*7
    if n==9:return [1,0,0,1,0,0,1]
    raise ValueError(n)
def red(x,n):
    p=cyl(n);l=len(p)-1;a=list(x)
    for i in reversed(range(l,n)):
        v=a[i]
        for j,q in enumerate(p):a[i-l+j]-=q*v
    return tuple(a[:l])
def case(n,sp,sm,opts):
    m=len(sp);ip=inverse(sp);im=inverse(sm);ext={i for i in range(m) if sp[i]!=sm[i]};reg=[i for i in range(m) if i not in ext]
    S=reg if opts==0 else reg[::2]
    ck(S,'nonempty test scope')
    rng=random.Random(582+sum((i+1)*v for i,v in enumerate(sp))+13*n+m)
    words=list(product(range(n),repeat=m));H=[];phis=[]
    for sig in (sp,sm):
        h=[0]*m; tab=[]
        for i,j in enumerate(sig):
            on=i in S or j in S
            modes=[(rng.randrange(-5,6),rng.randrange(-2,3)) for _ in range(1+(i%2))] if on else []
            T=[]
            for x in range(n): # input before this edge
                row=[]
                for y in range(n): # output
                    pos=y;phase=0
                    for k,l in modes:phase+=k*(pos+pow(2,-1,n)*l);pos+=l
                    phase-=pow(8,-1,n)*(3*pos*pos-2*pos*x+3*x*x)
                    if not on:phase+=((y*y*y+2*y)%n)
                    row.append(phase%n)
                T.append(row)
            tab.append(T)
            for k,l in modes:h[j]+=4*k-3*l;h[i]+=l
        H.append(h);phis.append([sum(tab[i][w[i]][w[j]] for i,j in enumerate(sig))%n for w in words])
    def positive(w,s,inv):return tuple((-6*w[i]+w[s[i]]+w[inv[i]])%n for i in S)
    def standard(w):return tuple((-6*w[i]+w[i-1]+w[(i+1)%m])%n for i in S)
    valp=[positive(w,sp,ip) for w in words];valm=[positive(w,sm,im) for w in words];std=[standard(w) for w in words]
    forced=tuple((H[1][i]-H[0][i])%n for i in S)
    out=defaultdict(lambda:[0]*n);wrong=defaultdict(lambda:[0]*n);allmass=[0]*n
    for i,wp in enumerate(words):
        for j,wm in enumerate(words):
            phase=(phis[0][i]-phis[1][j])%n;nu=tuple((a-b)%n for a,b in zip(valp[i],valm[j]))
            nw=tuple((a-b)%n for a,b in zip(std[i],std[j]))
            out[nu][phase]+=1;wrong[nw][phase]+=1;allmass[phase]+=1
    for key,vals in out.items():ck(red(vals,n)==(red(allmass,n) if key==forced else tuple([0]*(len(cyl(n))-1))),'exact exclusive mixed-force bin')
    ck(red(out[forced],n)==red(allmass,n),'all nonresonant cells killed')
    bad=sum(1 for k,v in wrong.items() if k!=forced and any(red(v,n)))
    # independent random direct 4u coordinate shifts and invariance of the actual mixed force.
    for _ in range(60):
        x=rng.choice(words);y=rng.choice(words);u=[rng.randrange(n) if i in S else 0 for i in range(m)]
        xp=tuple((z+4*v)%n for z,v in zip(x,u));yp=tuple((z+4*v)%n for z,v in zip(y,u))
        uu=lambda w,s:sum(3*w[i]**2-2*w[i]*w[j]+3*w[j]**2 for i,j in enumerate(s))
        change=-pow(8,-1,n)*(uu(xp,sp)-uu(x,sp)-uu(yp,sm)+uu(y,sm))
        eta=[mixed(x,y,sp,sm,ip,im,i) for i in S]
        ck((change-sum(q*u[i] for i,q in zip(S,eta)))%n==0,'quadratic terms cancel on free shift subspace')
        ck(all((mixed(xp,yp,sp,sm,ip,im,i)-v)%n==0 for i,v in zip(S,eta)),'restricted force test stays invariant')
    return dict(N=n,slots=m,positive=ty(sp),negative=ty(sm),seams=sorted(ext),regular_test=S,
                prescribed_residual=forced,cyclotomic_bins=len(out),doubled_words=len(words)**2,
                false_nonzero_wrong_chronological_bins=bad,hybrid_predecessors=sum(ip[i]!=im[i] for i in S))
def cd(x,n):
    x%=n;return x if x<=n//2 else x-n
@lru_cache(None)
def invertTri(k,cyc):
    A=[[F(i==j) for j in range(k)] for i in range(k)]
    M=[[F(0)]*k for _ in range(k)]
    for i in range(k):
        M[i][i]-=6
        if cyc or i>0:M[i][(i-1)%k]+=1
        if cyc or i+1<k:M[i][(i+1)%k]+=1
    M=[a+b for a,b in zip(M,A)]
    for i in range(k):
        p=M[i][i];M[i]=[x/p for x in M[i]]
        for j in range(k):
            if j!=i:
                p=M[j][i];M[j]=[x-p*y for x,y in zip(M[j],M[i])]
    return [x[k:] for x in M]
def arc_case(sp,sm,n,niter):
    rng=random.Random(sum(sp)+2*sum(sm)+n);ip=inverse(sp);im=inverse(sm);m=len(sp)
    E={i for i in range(m) if sp[i]!=sm[i]};R=set(range(m))-E;left=set(R);queues=[]
    for i in sorted(R):
        if ip[i] not in E:continue
        u=i;s=[]
        while u in left:s.append(u);left.remove(u);u=sp[u]
        ck(s and u in E,'path endpoint')
        queues.append((s,False))
    while left:
        i=min(left);u=i;s=[]
        while u in left:s.append(u);left.remove(u);u=sp[u]
        ck(u==i,'intact shared cycle');queues.append((s,True))
    good=diff=nonzero=0
    for _ in range(niter):
        x=[rng.randrange(n) for _ in range(m)];y=[rng.randrange(n) for _ in range(m)]
        for seg,cyc in queues:
            k=len(seg);ds=[x[i]-y[i] for i in seg]
            leftb=x[ip[seg[0]]]-y[im[seg[0]]];rightb=x[sp[seg[-1]]]-y[sp[seg[-1]]]
            rr=[cd(mixed(x,y,sp,sm,ip,im,i),n) for i in seg]
            if max(map(abs,rr))>1:continue
            good+=1;diff+=not cyc and leftb%n!=(x[ip[seg[0]]]-y[ip[seg[0]]])%n;nonzero+=any(rr)
            eps=[sum(a*F(b,n) for a,b in zip(line,rr)) for line in invertTri(k,cyc)]
            qq=[F(a,n)-v for a,v in zip(ds,eps)]
            ck(max(map(abs,eps))<=F(1,4*n),'hybrid inverse shadow accuracy')
            for j in range(k):
                pred=qq[j-1] if cyc or j>0 else F(leftb,n)
                succ=qq[(j+1)%k] if cyc or j<k-1 else F(rightb,n)
                ck((-6*qq[j]+pred+succ).denominator==1,'hybrid arc is truly bare')
    return good,diff,nonzero
cases=[
 (3,canonical((1,3)),canonical((2,2)),0),
 (5,canonical((2,2)),canonical((4,)),0),
 (3,canonical((2,3)),canonical((1,4)),0),
 (3,canonical((1,2,2)),canonical((2,3)),1),
 (3,conjugate(canonical((2,4)),(3,5,1,4,0,2)),conjugate(canonical((1,5)),(3,5,1,4,0,2)),0),
 (7,canonical((1,2)),canonical((3,)),0),
 (9,canonical((2,)),canonical((2,)),0),
 (3,canonical((1,1,2)),canonical((1,1,2)),1)]
rows=[case(*x) for x in cases];ck(sum(r['false_nonzero_wrong_chronological_bins'] for r in rows)>0,'broken simplification detected')
scores=[arc_case(a,b,11,2200) for n,a,b,o in cases];sums=[sum(i) for i in zip(*scores)]
print(json.dumps(dict(scope='exact outgoing mismatch minimum versus every relabeling to eight slots; exact cyclotomic joint bins; separate rational hybrid endpoint shadows',
    permutation_pairs_with_positive_canonical=tested,clock_type_pairs=types,largest_tested_minimum=maxseams,
    maximum_saved_against_unjoined_bound=maxsave,exact_doubled_words=sum(r['doubled_words'] for r in rows),
    exact_cyclotomic_bins=sum(r['cyclotomic_bins'] for r in rows),nonzero_bins_if_wrong_chronology=sum(r['false_nonzero_wrong_chronological_bins'] for r in rows),
    hybrid_shadow_arcs=sums[0],hybrid_predecessor_value_distinct=sums[1],genuinely_nonzero_clean_forces=sums[2],rows=rows),indent=2))
