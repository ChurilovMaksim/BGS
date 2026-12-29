#!/usr/bin/env python3
"""True-torus integer carry, cyclic cluster count and all-offset Boolean
total-variation identities for original L, exact rational test amplitudes.
This does not compute the nonlinear W6 activation constant or pressure."""
import sys
if sys.flags.optimize or not __debug__:raise RuntimeError('Optimized interpreter refused')
import json
from collections import Counter,deque
from itertools import combinations
from math import comb,prod
def ck(q,m):
    if not q:raise ArithmeticError(m)
def L(x):a,b=x;return 3*a-4*b,-2*a+3*b
def plus(x,y):return (x[0]+y[0],x[1]+y[1])
def sub(x,y):return (x[0]-y[0],x[1]-y[1])
def md(x,D):return tuple(t%D for t in x)
def ctr(x,D):return tuple((t+D//2)%D-D//2 for t in x)
def sup(x):return max(map(abs,x))
def torus(m):
    A,B=(1,0),(0,1)
    for _ in range(m):A,B=L(A),L(B)
    a,c=1-A[0],-A[1];b,d=-B[0],1-B[1];det=a*d-b*c;D=abs(det)
    # Inverse image (I-L^m)^(-1) Z^2 modulo Z^2 from both adjugate columns.
    step=[md(z,D) for z in [(d,-c),(-b,a)]]
    todo=deque([(0,0)]);root={(0,0)}
    while todo:
        u=todo.popleft()
        for e in step:
            v=md(plus(u,e),D)
            if v not in root:root.add(v);todo.append(v)
    ck(len(root)==D and D>0,'fixed group determinant');return D,sorted(root)
def carries():
    contacts=letters=words=0;dims=[];seams=0;nonzero=0;ghost=0
    for m in range(1,7):
        D,g=torus(m);dims.append(D);codes=set();hist=Counter()
        for u in g:
            x=ctr(u,D);word=[];seams+=int(-D//2 in x)
            for _ in range(m):
                a=L(x);n=ctr(a,D);c=tuple((ns-as_)//D for ns,as_ in zip(n,a));ck(sub(n,a)==tuple(D*t for t in c),'integer carry')
                if c!=(0,0):
                    ck(28*sup(x)>=D,'positive date certificate');contacts+=1
                word.append(c);hist[c]+=1;x=n
            ck(x==ctr(u,D) and tuple(word)not in codes,'unique canonical circular carry')
            ck(any(c!=(0,0)for c in word)==(u!=(0,0)),'homogeneous kernel')
            codes.add(tuple(word));words+=1;nonzero+=u!=(0,0)
        letters+=len(hist)
        # Nonzero integer lift impulse pairs can have identically zero torus image.
        x=(D,0);a=sub(x,L((0,0)));b=sub((0,0),L(x))
        ck(a!=(0,0)and b!=(0,0)and md(x,D)==(0,0)and plus(L(a),b)==(0,0),'ghost pair')
        ghost+=1
    return dict(periods=list(range(1,7)),group_cardinalities=dims,unique_words=words,nonzero=nonzero,nonzero_date_witnesses=contacts,alphabet_classes_sum=letters,half_open_seams=seams,explicit_ghost_negatives=ghost)
def clusters():
    cases=tot=rag=0;dense=wraps=0
    for m in range(1,15):
      for R in range(1,min(6,m)+1):
        count=Counter()
        for mask in range(1,1<<m):
            J=[i for i in range(m)if mask>>i&1];j=len(J)
            gaps=[J[0]+m-J[-1]]+[b-a for a,b in zip(J,J[1:])]
            s=sum(g>R for g in gaps)
            if s==0:
                ck(j*R>=m,'no long gap negative');dense+=1
            else:
                count[s,j]+=3**j
                if gaps[0]<=R:wraps+=1
            tot+=1
        for (s,j),v in count.items():
            ck(v<=comb(m,s)*(2*R*3)**j,'cyclic rooted alphabet count')
            rag+=1
        cases+=1
    return dict(cases=cases,cyclic_support_masks=tot,letter_weighted_buckets=rag,dense_tests=dense,wrap_clusters=wraps)
def union():
    pairs=weighted=neg=clear=0;scales=[]
    for m in (1,2,3):
        D,roots=torus(m)
        orbit=[]
        for x in roots:
            line=[x]
            for t in range(m-1):line.append(md(L(line[-1]),D))
            orbit.append(line)
        # Nonflat orbit-invariant amplitudes and a nonsymmetric joint sensor;
        # no signed/native phase inference follows from this family.
        a=[1+max(i+2*j for i,j in line)%7 for line in orbit]
        d=sum(t*t for t in a);den=4*D*D
        seeds=tuple(range(m));Is=[S for j in range(1,m+1) for S in combinations(seeds,j)]
        for K in (1,2):
            B=den**(m*K);zac=0;A={I:[0,0]for I in Is}
            for ix0,x in enumerate(roots):
                for iy,y in enumerate(roots):
                    z=[]
                    for s in seeds:
                        tprod=1
                        for t in seeds:
                            xt,yt=orbit[ix0][t],orbit[iy][(s+t)%m]
                            w=sup(ctr(sub(yt,xt),D))
                            v=sup(ctr(xt,D));tprod*=den-w*(D+v)
                        z.append(tprod**K)
                        ck((z[-1]==B)==(x==orbit[iy][s]),'exact alignment predicate')
                    amp=a[ix0]*a[iy];zac+=amp*z[0]
                    for I in Is:
                        k=len(I);bi=B**k
                        u=bi-prod(B-z[s]for s in I)
                        real=any(x==orbit[iy][s]for s in I)
                        e=abs(u-bi*real)
                        ck((u==bi if real else u<=sum(z[s]for s in I)*B**(k-1)),'clipped union')
                        A[I][0]+=amp*e
                        # Highly non-reroot-invariant signed test with |test|<=1.
                        f=(ix0+3*iy*iy+2*ix0*iy)%75-37
                        A[I][1]+=amp*f*(u-bi*real)
                        if real and sum(z[s]for s in I)*B**(k-1)>bi:neg+=1
                        weighted+=1
                    pairs+=1
            for I,(tv,score) in A.items():
                target=len(I)*(zac-d*B)*B**(len(I)-1)
                ck(tv<=target and abs(score)<=37*tv,'rootwise weighted total variation')
                if len(I)==1:ck(tv==target,'singleton exact')
                clear+=1
            scales.append(dict(m=m,K=K,root_count=D,all_offset_strict=A[Is[-1]][0]<len(seeds)*(zac-d*B)*B**(m-1)))
    ck(neg>0,'sum versus union witness')
    return dict(actual_root_pairs_with_K=pairs,weighted_subsets=weighted,TV_inequalities=clear,sum_instead_of_union_failures=neg,scales=scales)
print(json.dumps(dict(scope='true bare group + exact rational nonflat comparator, not nonlinear activation pressure', carries=carries(), counting=clusters(), union=union()),sort_keys=True,indent=2))
