"""Exact finite synthetic tests of the force-code algebra, not the native asymptotic gap."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')

from collections import defaultdict
from itertools import product, permutations
from math import gcd
import json
from random import Random

# Every mathematical check is an explicit exception; optimized invocation is separately refused above.
checks = defaultdict(int)
def check(predicate, category):
    if not predicate:
        raise ValueError(f'FAILED: {category} at successful count {checks[category]}')
    checks[category] += 1

# Pairs (a,b) denote a+b*z, z^2+z+1=0. No floating-point complex arithmetic.
Z=(0,0); I=(1,0); roots=[I,(0,1),(-1,-1)]
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(x,y): return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]-x[1]*y[1])
def bar(x): return (x[0]-x[1],-x[1])
def nrm(x): return x[0]*x[0]-x[0]*x[1]+x[1]*x[1]
def sm(xs):
    a=b=0
    for x,y in xs:a+=x;b+=y
    return a,b
def mats(A,B):return [[sm(mul(x,y) for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def trace(A):return sm(A[i][i] for i in range(len(A)))
def eye(n):return [[I if i==j else Z for j in range(n)] for i in range(n)]
def house(v):
    s=sum(x*x for x in v)
    return [[((s if i==j else 0)-2*x*y,0) for j,y in enumerate(v)] for i,x in enumerate(v)],s

def plus(x,y,n=3):return tuple((a+b)%n for a,b in zip(x,y))
def neg(x,n=3):return tuple((-a)%n for a in x)
def shift(x,t=1):return x[t%len(x):]+x[:t%len(x)]
def L(x,n=3):return tuple((6*x[i]-x[i-1]-x[(i+1)%len(x)])%n for i in range(len(x)))
def f_apply(w,x,p,n=3):return tuple(sum(a*x[(j+i*p)%len(x)] for i,a in enumerate(w))%n for j in range(len(x)))
def period(x):return next(i for i in range(1,len(x)+1) if shift(x,i)==x)
def mu(n):
    z=1;d=2
    while d*d<=n:
        if n%d==0:
            n//=d;z=-z
            if n%d==0:return 0
        d+=1
    return z if n==1 else -z
def dft(A,G,m):
    # Positive sign: successive exact one-coordinate transforms, no |G| normalization.
    a=A
    for j in range(m):
        a={v:sm(mul(a[v[:j]+(t,)+v[j+1:]],roots[v[j]*t%3]) for t in range(3)) for v in G}
    return a

def test_odd_unitary(m):
    U1,d1=house((1,2,2));U2,d2=house((2,1,-1)); D=[[roots[(i*i)%3] if i==j else Z for j in range(3)] for i in range(3)]
    U=mats(U1,mats(D,U2));den=d1*d2
    # Extra nontrivial row/column phases and non-circulant unitary mixing.
    U=[[mul(U[i][j],roots[(i+2*j*j)%3]) for j in range(3)] for i in range(3)]
    UU=mats(U,[[bar(U[j][i]) for j in range(3)] for i in range(3)])
    check(UU==[[(den**2,0) if i==j else Z for j in range(3)] for i in range(3)],'calibrated_exact_unitary')
    G=list(product(range(3),repeat=m));zero=G[0];f={}
    for x in G:
        y=I
        for i,j in zip(x,shift(x)):y=mul(y,U[i][j])
        f[x]=y
    C={d:sm(mul(f[x],bar(f[plus(x,d)])) for x in G) for d in G}
    check(any(v[1] for v in C.values()),'actual_nonreal_autocorrelation_orientation')
    # Separate rank-N two-colour local transfer, not the path Fourier algorithm.
    for d in G:
        V=eye(3)
        for h,s in zip(d,shift(d)):
            edge=[[mul(U[i][j],bar(U[(i+h)%3][(j+s)%3])) for j in range(3)] for i in range(3)]
            V=mats(V,edge)
        check(trace(V)==C[d] and bar(C[d])==C[neg(d)],'true_two_colour_trace_and_hermitian')
    byforce=defaultdict(list)
    for d in G:byforce[L(d)].append(d)
    K=len(byforce[zero]);check(K<=9 and all(len(xs)==K for xs in byforce.values()),'true_force_fibre_kernel')
    B={r:sm(C[d] for d in byforce.get(r,[])) for r in G};F=dft(f,G,m);BF=dft(B,G,m)
    for v in G:
        check(BF[v]==(nrm(F[neg(L(v))]),0),'closed_gauge_intensity_sign')
    check(sum(nrm(z) for z in BF.values())==len(G)*sum(nrm(z) for z in B.values()),'exact_full_force_parseval')
    # Far/clean are analytically controlled in the theorem, not simulated here. Imp is tested on all G.
    imp={r:(B[r] if period(r)<m else Z) for r in G};FI=dft(imp,G,m)
    proper=[p for p in range(1,m) if m%p==0]; Fs={}
    for p in proper:
        Fs[p]=dft({r:B[r] if shift(r,p)==r else Z for r in G},G,m)
    for v in G:
        check(FI[v]==sm(mul((-mu(m//p),0),Fs[p][v]) for p in proper), 'all_mark_imprimitive_mobius')
    for k in range(2,m+1):
        if m%k:continue
        p=m//k;flt=[[(1,)*k],[(1,-1)+(0,)*(k-2)],[(1,0)*(k//2)] if k%2==0 else [(2,)+(1,)*(k-1)],[(1,)*k,tuple(range(1,k+1))]]
        for rows in flt:
            syndrome=lambda x:tuple(f_apply(a,x,p) for a in rows)
            b2r=defaultdict(list); z2d=defaultdict(list)
            for r in G:b2r[syndrome(r)].append(r)
            for d in G:z2d[syndrome(d)].append(d)
            # Independently fold block-by-block and compute every joint integer row via explicit cyclic rotations.
            for d in G:
                for i,w in enumerate(rows):
                    for j in range(p):
                        c=tuple(d[u*p+j] for u in range(k)); Mc=tuple(sum(w[(h-u)%k]*c[h] for h in range(k))%3 for u in range(k));
                        check(Mc==tuple(syndrome(d)[i][u*p+j] for u in range(k)),'exact_circulant_fold_columns')
                check(syndrome(L(d))==tuple(L(z) for z in syndrome(d)),'force_commutation_all_tested_words')
            first=defaultdict(lambda:Z);second=defaultdict(lambda:Z)
            for z,ds in z2d.items():
                b=tuple(L(zv) for zv in z); first[b]=add(first[b],sm(C[d] for d in ds));
                second[b]=add(second[b],sm(mul(C[d],C[neg(plus(d,h))]) for d in ds for h in byforce[zero]));
            for b,rs in b2r.items():
                check(first[b]==sm(B[r] for r in rs) and second[b]==(sum(nrm(B[r]) for r in rs),0),'all_target_code_Fourier_and_doubled_trace')
                check(all(all(t==0 for t in z) for z in b)==(zero in rs),'zero_syndrome_exact_membership')
            if K>1:
                b0=syndrome(zero);wrong=sum(nrm(C[d]) for d in G if syndrome(L(d))==b0)
                check(wrong!=second[b0][0],'reject_omitted_kernel_cross_terms')
    return {'m':m,'alphabet':3,'groupsize':len(G),'force_kernel':K,'unitary_denominator':den}

def abstract_cycles():
    rr=Random(62072)
    for k in range(2,10):
        rotations=list(range(k)); central=[p for p in permutations(rotations) if all(p[(i+1)%k]==(p[i]+1)%k for i in rotations)]
        check(len(central)==k,'actual_seam_permutation_trace')
        allwords=[a for a in product((-1,0,1),repeat=k) if any(a)]
        cases=[(w,) for w in allwords]+[(rr.choice(allwords),rr.choice(allwords)) for _ in range(46)]
        d=sorted(q for q in range(1,k+1) if k%q==0)
        for q in d:
            nav=sum(1 for j in rotations if [s for s in d if j%(k//s)==0]==[s for s in d if s%q==0]);check(nav==sum(gcd(i,q)==1 for i in range(1,q+1)),'boolean_exact_totient_atoms')
        for words in cases:
            cols=[tuple(w[(i-l)%k] for w in words for l in rotations) for i in rotations]
            distinct=set(cols);ts=sum(all(shift(w,s)==w for w in words) for s in rotations)
            cnt=sum(all(cols[p[i]]==cols[i] for i in rotations) for p in central)
            check(cnt==ts,'permutation_seam_vs_filter_stabilizer')
            # Distinct doubled columns, and explicit exact integral separation (base 7 handles coeffs -1,0,1 and pair bits here).
            ext=[(c if j==0 else (0,)*len(c))+tuple(int(i==h) for h in rotations) for j in (0,1) for i,c in enumerate(cols)]
            weights=[sum(x*7**u for u,x in enumerate(c)) for c in ext]
            check(len(set(weights))==2*k and 0 not in weights,'doubled_exact_singleton_weight_classes')
            check(all(any(x) for x in distinct),'no_zero_column_hypothesis')
    # No numerical small-N experiment may assert the proven asymptotic rate.
    # Rational denominators and a nontrivial force kernel are both deliberately present.

def test_composite():
    n=9;m=4;g=list(product(range(n),repeat=m));zero=g[0];rows=((1,-1),(3,3));p=2
    kernel=[d for d in g if L(d,n)==zero]; img=defaultdict(list)
    witness=False
    for d in g:
        f=L(d,n);img[f].append(d)
        witness |= period(f)<m and period(d)==m
        for w in rows:
            check(f_apply(w,f,p,n)==L(f_apply(w,d,p,n),n),'odd_composite_filter_force_commutation')
    check(witness and 1<len(kernel)<=n*n and all(len(ds)==len(kernel) for ds in img.values()),'composite_primitive_offset_imprimitive_force')
    # Modulus shares factors with a chosen weight; no inversion of that weight.
    check(gcd(rows[1][0],n)==3,'nonunit_weight_control')

if __name__=='__main__':
    xs=[test_odd_unitary(m) for m in (3,4,6)];abstract_cycles();test_composite();print(json.dumps({'status':'PASS','exact_ring':'Eisenstein integers (common denominators omitted only on both sides)','cases':xs,'check_counts':dict(sorted(checks.items())),'scope':'finite algebra and negative controls only; no native asymptotic or peer review'},sort_keys=True))
