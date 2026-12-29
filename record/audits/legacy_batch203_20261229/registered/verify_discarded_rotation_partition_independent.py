#!/usr/bin/env python3
"""Independent finite tests of cyclic source, once-counting, folded targets and pivot interference. Not a fixed-map limit proof."""
if not __debug__:raise RuntimeError('Optimized verification is not permitted.')
import numpy as np,itertools,math,json
from collections import Counter
from fractions import Fraction as F
def chk(t,s):
    if not t:raise ValueError(s)
def L(x,n):return tuple((6*v-x[j-1]-x[(j+1)%len(x)])%n for j,v in enumerate(x))
def delta(x,s,n):return tuple((x[(j+s)%len(x)]-v)%n for j,v in enumerate(x))
def fold(x,p,n):return tuple(sum(x[j::p])%n for j in range(p))
def periods(x): return min(d for d in range(1,len(x)+1) if len(x)%d==0 and all(x[i]==x[(i+d)%len(x)] for i in range(len(x))))
def count1():
    qs=0;bad=0;nm=0
    for n,m in [(3,4),(3,6),(5,4)]:
        w=list(itertools.product(range(n),repeat=m))
        P=np.array([[F((1+(i-j)%n),n*(n+1)//2) for j in range(n)] for i in range(n)],dtype=object)
        weights={x:math.prod(P[x[j],x[(j+1)%m]] for j in range(m)) for x in w}
        chk(sum(weights.values())==np.trace(np.linalg.matrix_power(P,m)),'unrenormalized loop')
        for p in (v for v in range(1,m+1) if m%v==0):
            left=Counter();right=Counter()
            for x in w:
                seen=set()
                for s in range(1,m):
                    y=x[s:]+x[:s];d=tuple((a-b)%n for a,b in zip(y,x));r=L(d,n);qs+=1
                    target=L(delta(fold(x,p,n),s,n),n)
                    chk(fold(r,p,n)==target,'fold all k layers')
                    if periods(r)!=m:
                        bad+=1;continue
                    chk(y not in seen,'primitive force permits no duplicate rotation');seen.add(y);left[target]+=weights[x]
                for y in set(x[s:]+x[:s] for s in range(m))-{x}:
                    r=L(tuple((a-b)%n for a,b in zip(y,x)),n)
                    if periods(r)==m:right[fold(r,p,n)]+=weights[x]
            chk(left==right,'once-counted target weights');nm+=len(left)
    return qs,bad,nm
def strata():
    count=0;kerns=0;distinct=0
    for n,p in [(3,2),(3,3),(3,4),(3,5),(3,6),(5,3),(5,4),(7,3),(9,2)]:
        B=list(itertools.product(range(n),repeat=p))
        for s in range(1,p):
            g=math.gcd(s,p);hh={x for x in B if fold(x,g,n)==(0,)*g}
            image={L(delta(x,s,n),n) for x in B};chk(image=={L(x,n) for x in hh},'actual support in target')
            # Directly generate recurrence pairs; compare with word enumeration,
            # without diagonalizing any matrix.
            hit=0
            for u,v in itertools.product(range(n),repeat=2):
                z=[u,v]
                while len(z)<p+2:z.append((6*z[-1]-z[-2])%n)
                tot=(sum(z[0:p:g])%n,sum(z[1:p+1:g])%n)
                if tot==(0,0):
                    chk(z[p:p+2]==[u,v] and tuple(z[:p]) in hh,'cyclic recovery');hit+=1
                kerns+=1
            chk(len(image)*hit==n**(p-g),'correct cardinality with nonunit coefficient');count+=1
            if len(image)<len(hh):distinct+=1
    # Native p=5 mod 41 special three exact equations, generated on all elementary differences.
    for i,j in itertools.product(range(5),repeat=2):
        x=[0]*5;x[i]+=1;x[j]-=1;y=L(x,41)
        for t in (1,10,37):chk(sum(a*pow(t,k,41) for k,a in enumerate(y))%41==0,'literal five-date dual');count+=1
    return count,kerns,distinct
def pivots():
    cnt=0
    for m in range(61,275):
        for p in [d for d in range(7,m+1) if m%d==0]:
            for s in range(1,min(11,p)):
                tau=sorted({i for i,c in enumerate(L(delta(tuple([1]+[0]*(p-1)),s,1009),1009)) if c})
                enlarged={(i+j)%p for i in tau for j in (-1,0,1)}
                occ=set();rows=[]
                for j in range(p):
                    h={(i+j)%p for i in enlarged}
                    if not h & occ:occ|=h;rows.append(j)
                pivot=[(j+tau[0])%p for j in rows]
                for i,j in itertools.combinations(pivot,2):chk((i-j)%m not in (0,1,m-1),'physical m-cycle edges disjoint')
                for i,j in itertools.permutations(range(len(pivot)),2):
                    chk(pivot[j]%p not in {(x+rows[i])%p for x in tau},'all-layer constraints independent at pivots')
                chk(len(rows)*len(enlarged)**2>=p,'greedy bound');cnt+=1
    return cnt
if __name__=='__main__':
    a,b,c=count1();h,k,d=strata();p=pivots()
    print(json.dumps(dict(status='PASS',actual_finite_fold_identity_tests=a,excluded_imprimitive_records=b,positive_loop_targets_resummed_independently=c,finite_strata_tests=h,recurrence_kernel_start_pairs=k,nontrivial_kernel_cases=d,disjoint_multilayer_pivot_sets=p),sort_keys=True,indent=2))
