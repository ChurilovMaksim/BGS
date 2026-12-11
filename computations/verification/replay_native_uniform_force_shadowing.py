#!/usr/bin/env python3
"""Independent finite cluster -> censored profile, and exact rational shadow controls.
No native asymptotic is estimated. Standard library only, no floats."""
from itertools import product
from fractions import Fraction as F
from collections import defaultdict, Counter
from functools import lru_cache
import random,json

z=(0,0); one=(1,0)
def add(a,b):return (a[0]+b[0],a[1]+b[1])
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def mul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cj(a):return a[0],-a[1]
def sm(xs):
    a=b=0
    for q,r in xs:a+=q;b+=r
    return a,b
def mm(A,B):
    cols=list(zip(*B));return [[sm(mul(x,y) for x,y in zip(row,c)) for c in cols] for row in A]
def tr(A):return sm(A[i][i] for i in range(len(A)))
def yes(x,w):
    if not x:raise ArithmeticError(w)
def cdist(r,n):
    r%=n;return r if r<=n//2 else r-n
def lf(d,n):return tuple((d[i-1]-6*x+d[(i+1)%len(d)])%n for i,x in enumerate(d))
def case(n,m,threshold):
    # A/n is an exact unitary: A=(nI-2 11*) diag(1,i,-1,-i,...).
    phases=[(1,0),(0,1),(-1,0),(0,-1)]
    A=[[((n*(i==j)-2)*phases[j%4][0],(n*(i==j)-2)*phases[j%4][1]) for j in range(n)] for i in range(n)]
    AAc=mm(A,[[cj(A[j][i]) for j in range(n)] for i in range(n)])
    yes(AAc==[[((i==j)*n*n,0) for j in range(n)] for i in range(n)],'unitarity')
    V=list(product(range(n),repeat=2));D=len(V);df=[(i-j)%n for i,j in V]
    E=[[mul(A[i][j],cj(A[k][l])) for j,l in V] for i,k in V]
    W=list(product(range(n),repeat=m))
    def path(w):
        a=one
        for j in range(m):a=mul(a,A[w[j]][w[(j+1)%m]])
        return a
    wp=[path(w) for w in W]; exact=defaultdict(lambda:z)
    def high(x):return abs(cdist(x,n))>=threshold
    def profile(S):return tuple(x if high(x) else -1 for x in S)
    for i,x in enumerate(W):
        for j,y in enumerate(W):
            nu=lf(tuple((v-w)%n for v,w in zip(x,y)),n)
            p=profile(nu);exact[p]=add(exact[p],mul(wp[i],cj(wp[j])))
    yes(sm(exact.values())==mul(sm(wp),cj(sm(wp))),'all coherent sums recovered')
    def edgefilter(idx,u,v,w):
        nu=(df[u]-6*df[v]+df[w])%n
        return high(nu) if idx=='H' else nu==idx
    @lru_cache(None)
    def H(spec):
        # spec is the local sequence of required tests. Endpoints are not summed.
        if not spec:return E
        ans=[]
        for a in range(D):
            dct={(a,v):E[a][v] for v in range(D)}
            for idx in spec:
                nxt={}
                for (u,v),old in dct.items():
                    for w in range(D):
                        if edgefilter(idx,u,v,w):
                            t=(v,w);nxt[t]=add(nxt.get(t,z),mul(old,E[v][w]))
                dct=nxt
            row=[z]*D
            for (p,w),x in dct.items():row[w]=add(row[w],x)
            ans.append(row)
        return ans
    def required(spec):
        # Exact transfer over all unmarked times. Tests can be specified high values.
        if all(x is not None for x in spec):
            # For the full circle use the exact finite memory transfer, with
            # start state=(time -1,time 0). Sparse-state trace, independently.
            oo=z
            for u in range(D):
                for v in range(D):
                    buf={(u,v):one}
                    for idx in spec:
                        new={}
                        for (a,b),coef in buf.items():
                            for c in range(D):
                                if edgefilter(idx,a,b,c):
                                    key=(b,c);new[key]=add(new.get(key,z),mul(coef,E[b][c]))
                        buf=new
                    oo=add(oo,buf.get((u,v),z))
            return oo
        loose=[i for i in range(m) if spec[i] is None]; mats=[]
        for j,t in enumerate(loose):
            nextt=loose[(j+1)%len(loose)];gap=(nextt-t-1)%m
            mats.append(H(tuple(spec[(t+h)%m] for h in range(1,gap+1))))
        a=mats[0]
        for b in mats[1:]:a=mm(a,b)
        return tr(a)
    def fromdirect(spec):
        return sm(x for pat,x in exact.items()
                   if all(s is None or (s=='H' and v!=-1) or v==s for s,v in zip(spec,pat)))
    pats=list(product([None,'H'],repeat=m));mom={};pairs=0
    for p in pats:
        val=required(p);yes(val==fromdirect(p),'all cyclic run factorizations');mom[p]=val
    for pat in list(product([False,True],repeat=m)):
        arr=z
        for ext in product(*[[True] if b else [False,True] for b in pat]):
            v=mom[tuple('H' if b else None for b in ext)]
            arr=(sub if (sum(ext)-sum(pat))%2 else add)(arr,v)
        want=sm(v for p,v in exact.items() if tuple(x!=-1 for x in p)==pat)
        yes(arr==want,'exact active-set inversion')
    # Prescribed modular bad values and mixed prescribed/unspecified high masks.
    rng=random.Random(9953+n*41+m)
    for _ in range(16):
        p=rng.choice(list(exact));spec=tuple((rng.choice([x,'H',None]) if x!=-1 else None) for x in p)
        if all(v is not None for v in spec) and m>=4:spec=(None,)+spec[1:]
        yes(required(spec)==fromdirect(spec),'prescribed modular force cluster')
        pairs+=1
    opencount=0
    if m<=3:
        # All entries of fixed open-endpoint, interior-required masks.
        hists=[[defaultdict(lambda:z) for _ in range(D)] for _ in range(D)]
        for word in product(range(D),repeat=m+1):
            ww=one
            for i in range(m):ww=mul(ww,E[word[i]][word[i+1]])
            mask=tuple(high((df[word[i-1]]-6*df[word[i]]+df[word[i+1]])%n) for i in range(1,m))
            hists[word[0]][word[-1]][mask]=add(hists[word[0]][word[-1]][mask],ww)
        for mask in product([False,True],repeat=m-1):
            cut=[0]+[j+1 for j,t in enumerate(mask) if not t]+[m]
            mats=[H(('H',)*(b-a-1)) for a,b in zip(cut,cut[1:])]
            ans=mats[0]
            for t in mats[1:]:ans=mm(ans,t)
            for i,j in product(range(D),repeat=2):
                cv=sm(v for p,v in hists[i][j].items() if all(not x or y for x,y in zip(mask,p)))
                yes(ans[i][j]==cv,'open all-endpoint operator transfer factorization');opencount+=1
    return dict(N=n,m=m,doubled_paths=len(W)**2,exact_censored_profiles=len(exact),active_sets=len(pats),
                open_endpoint_cluster_comparisons=opencount,
                prescribed_profile_cluster_tests=pairs,nonzero_bad_censored_profiles=sum(1 for p,v in exact.items() if p!=(-1,)*m and v!=z))

def inv(A):
    n=len(A); M=[[F(v) for v in r]+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    det=F(1)
    for i in range(n):
        j=next(j for j in range(i,n) if M[j][i])
        if i!=j:M[i],M[j]=M[j],M[i];det=-det
        p=M[i][i];det*=p;M[i]=[v/p for v in M[i]]
        for j in range(n):
            if j!=i:
                p=M[j][i];M[j]=[x-p*y for x,y in zip(M[j],M[i])]
    return det,[r[n:] for r in M]
def realL(m):
    A=[[0]*m for _ in range(m)]
    for i in range(m):A[i][i]-=6;A[i][(i-1)%m]+=1;A[i][(i+1)%m]+=1
    return A
def matvec(A,x):return tuple(sum(u*v for u,v in zip(row,x)) for row in A)
dv0,dv1=2,6;inverses={}
for m in range(1,19):
    detm,Li=inv(realL(m));yes(abs(detm)==dv1-2,'periodic group order')
    yes(all(sum(abs(x) for x in row)==F(1,4) and all(t<0 for t in row) for row in Li),'exact inverse norm')
    inverses[m]=Li;dv0,dv1=dv1,6*dv1-dv0

# Dirichlet inverse guard and exact sharpness of the universal diamond conversion:
# the partial transpose of the normalized conjugate maximally entangled pure
# projector is the swap/N, with these known multiplicities (swap is involutive).
for m in range(2,19):
    D=[[(-6 if i==j else int(abs(i-j)==1)) for j in range(m-1)] for i in range(m-1)]
    dd,J=inv(D)
    yes(all(sum(abs(t) for t in row)<=F(1,4) for row in J),'Dirichlet inverse norm')
for n in range(2,18):
    swap=[j*n+i for i,j in product(range(n),repeat=2)]
    yes(all(swap[swap[i]]==i for i in range(n*n)),'swap isometry')
    fixed=sum(i==j for i,j in enumerate(swap));both=(n*n-fixed)//2
    yes(F(fixed+2*both,n)==n,'partial-transpose trace norm sharp universal factor')
shadows=[]
for n,m,threshold in [(7,2,1),(7,3,1),(11,3,2),(13,3,2),(7,4,1),(9,4,2)]:
    A=realL(m); Li=inverses[m]; cnt=0; fibers=defaultdict(set)
    delta=F(threshold,n);yes(delta<F(1,4),'unique small-threshold witness')
    for d in product(range(n),repeat=m):
        nu=lf(d,n); rr=tuple(F(cdist(x,n),n) for x in nu)
        if max(map(abs,rr))>delta:continue
        eps=matvec(Li,rr); q=tuple((F(x,n)-v)%1 for x,v in zip(d,eps))
        yes(max(map(abs,eps))<=delta/4 and all(z.denominator==1 for z in matvec(A,q)),'true periodic shadow')
        fibers[nu].add(q);cnt+=1
    sizes=set(map(len,fibers.values()));yes(len(sizes)==1,'each low fiber has equal distinct shadows')
    shadows.append(dict(N=n,m=m,visible=int(cnt),nonempty_low_fibers=len(fibers),distinct_shadows_per_fiber=next(iter(sizes))))
rows=[case(3,2,1),case(3,3,1),case(3,4,1),case(3,5,1),case(5,2,2),case(5,3,2)]
print(json.dumps(dict(scope='exact cyclic cluster products and censored-profile inversion on rational unitaries; separate exact rational shadow controls, not a spectral limit',
    exact_doubled_paths=sum(r['doubled_paths'] for r in rows),tested_time_subsets=sum(r['active_sets'] for r in rows),
    prescribed_modular_cluster_checks=sum(r['prescribed_profile_cluster_tests'] for r in rows),
    open_all_endpoint_cluster_checks=sum(r['open_endpoint_cluster_comparisons'] for r in rows),
    exact_shadowed_grid_vectors=sum(r['visible'] for r in shadows),periodic_inverse_and_determinant_orders=18,dirichlet_inverse_orders=17,sharp_diamond_transpose_dimensions=16,
    cluster_controls=rows,real_shadow_controls=shadows),indent=2))
