"""Finite exact arithmetic & actual synthetic path replay; does not numerically assert a native semiclassical limit."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from collections import Counter,defaultdict
from itertools import product,combinations,permutations
from math import gcd,prod
from random import Random
import json
from verify_native_cyclic_force_codes_finite import I,Z,roots,house,mats,add,mul,bar,sm,nrm,L,shift,period,mu
cnt=Counter()
def check(p,s):
    if not p:raise RuntimeError('failed '+s)
    cnt[s]+=1
def corr(z,s,N):return tuple((a-b)%N for a,b in zip(shift(z,s),z))
def Sigma(x,p,n):return tuple(sum(x[j::p])%n for j in range(p))
def divs(m):return [z for z in range(1,m+1) if m%z==0]
def sub(a,b,n):return tuple((x-y)%n for x,y in zip(a,b))
def phi(s):return sum(gcd(i,s)==1 for i in range(1,s+1))
def compose(g,h):
    z=Counter()
    for a,c in g.items():
        for b,v in h.items():z[a+b]+=c*v
    return z
def matmul(a,b,N):return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%N for i in (0,1) for j in (0,1))
def matadd(a,b,N):return tuple((x+y)%N for x,y in zip(a,b))
def matmod(a,N):return tuple(x%N for x in a)
Eye=(1,0,0,1);Zero=(0,0,0,0);A=(0,1,-1,6)
def geos(A,t,N):
    if not t:return Eye,Zero
    P,S=geos(A,t//2,N);P2=matmul(P,P,N);S2=matadd(S,matmul(P,S,N),N)
    return (P2,S2) if not t%2 else (matmul(P2,A,N),matadd(S2,P2,N))
def linear(a,x,n):return ((a[0]*x[0]+a[1]*x[1])%n,(a[2]*x[0]+a[3]*x[1])%n)
def vp(u):
    v=0
    while not u%41:u//=41;v+=1
    return v
def e(u):return 0 if u%5 else 1+vp(u)

def image_fibres():
    for n,p in [(3,i) for i in range(1,8)]+[(5,i) for i in range(1,6)]+[(7,3),(7,4),(7,5),(9,3),(9,4),(15,3)]:
        G=list(product(range(n),repeat=p))
        for g in divs(p):
            if g==p: continue
            H=[x for x in G if not any(Sigma(x,g,n))]
            V=Counter(L(x,n) for x in H);M=geos(geos(A,g,n)[0],p//g,n)[1]
            ker=sum(linear(M,x,n)==(0,0) for x in product(range(n),repeat=2))
            check(len(H)==n**(p-g) and len(V)*ker==len(H) and set(V.values())=={ker},'exact_fold_cardinality_general_odd_moduli')
            for s in range(1,p):
                if gcd(s,p)!=g:continue
                raw=Counter(L(corr(x,s,n),n) for x in G)
                check(set(raw)==set(V) and set(raw.values())=={n**g*ker},'all_shifts_same_gcd_full_image_and_constant_fibres')
    rng=Random(31987)
    for n in range(1,12):
        N=41**n
        for g in list(range(1,23))+[5*41**j*u for j in range(0,n+2) for u in (1,2,7)]+[41**j for j in range(1,n+1)]:
            for t in (1,2,3,5,41,205,41**(n+1),25*41**(n//2),rng.randrange(1,2001)):
                M=geos(geos(A,g,N)[0],t,N)[1];exp=min(n,e(g*t)-e(g))
                if exp==n:check(M==Zero,'pure_local_ring_full_tower_exponent_saturation')
                else:
                    norm=[z//41**exp for z in M]
                    check(all(z%41**exp==0 for z in M) and (norm[0]*norm[3]-norm[1]*norm[2])%41!=0,'pure_local_ring_two_independent_resolved_exponents')
    check(geos(A,5,41**4)[0]==matmod((-204,1189,-1189,6930),41**4),'native_fifth_cayley_matrix')
    p=5
    R=[[L(tuple(int(j==c)-int(j==4) for j in range(5)),2000001)[i] for c in range(4)] for i in range(4)]
    R=[[t-2000001 if t>1000 else t for t in row] for row in R]
    ds=[1]
    for k in range(1,5):
        h=0
        for ix in combinations(range(4),k):
            for iy in combinations(range(4),k):
                d=sum((-1)**sum(a>b for l,a in enumerate(P) for b in P[l+1:])*prod(R[i][iy[P[r]]] for r,i in enumerate(ix)) for P in permutations(range(k)));h=gcd(h,abs(d))
        ds.append(h)
    check([b//a for a,b in zip(ds,ds[1:])]==[1,1,41,41],'unrestricted_integer_smith_invariants_5_by_minors')
    # Exhaust all 41^2 actual image vectors from a rank-2 generator at N=41.
    cols=[L(tuple(int(j==q)-int(j==4) for j in range(5)),41) for q in range(4)]
    S={tuple((a*x+b*y)%41 for x,y in zip(cols[0],cols[1])) for a,b in product(range(41),repeat=2)}
    check(len(S)==41**2,'literal_five_fold_complete_41_image')
    for b in S:
        check(not sum(b)%41 and all(sum(pow(t,j,41)*v for j,v in enumerate(b))%41==0 for t in (10,37)),'literal_five_fold_both_native_row_syndromes')
    for n in (1,2,3,7):
        N=41**n
        for i in range(500):
            x=[rng.randrange(N) for _ in range(4)];x.append(-sum(x)%N);b=L(x,N)
            check(not sum(b)%N and all(not sum(pow(t,j,41)*v for j,v in enumerate(b))%41 for t in (10,37)),'lifted_literal_tower_five_target_necessary')
    check((1,40,0,0,0) not in S and (0,0,0,0,0) in S,'reject_total_zero_only_41_mask')

def physical_loop():
    V,a=house((1,2,2));W,b=house((3,-1,1));D=[[roots[(i*i)%3] if i==j else Z for j in range(3)] for i in range(3)]
    U=mats(V,mats(D,W));den=(a*b)**2
    P=[[nrm(z) for z in row] for row in U]
    check(all(sum(row)==den for row in P) and all(sum(col)==den for col in zip(*P)),'true_positive_position_loop_from_unitary')
    for m in range(3,8):
        G=list(product(range(3),repeat=m));pops={x:prod(P[i][j] for i,j in zip(x,shift(x))) for x in G}
        for p in divs(m):
            Vg=list(product(range(3),repeat=p))
            if p==m and m>5:continue
            base=Counter()
            for x,w in pops.items():base[Sigma(x,p,3)]+=w
            for s in range(1,m):
                real=Counter()
                for x,w in pops.items():
                    r=L(corr(x,s,3))
                    real[Sigma(r,p,3)]+=w
                ref=Counter()
                for h,w in base.items():ref[L(corr(h,s,3))]+=w
                check(real==ref,'true_rotation_force_distribution_commutes_all_folds')
            # Full signed microsums on a censored toy detector rather than a synthetic asymptotic assertion.
            if m<=4:
                f={x:I for x in G}
                for x in G:
                    for i,j in zip(x,shift(x)):f[x]=mul(f[x],U[i][j])
                true=defaultdict(list);rot=defaultdict(list);neg=defaultdict(list);full=defaultdict(list)
                for x in G:
                    rots={shift(x,t) for t in range(m)}
                    for y in G:
                        r=L(sub(y,x,3));amp=mul(f[x],bar(f[y]));h=Sigma(r,p,3)
                        discarded=r[0]==1 or r[-1]==2
                        if not discarded:continue
                        if period(r)==m:
                            true[h].append(amp)
                            (rot if y in rots else neg)[h].append(amp)
                        c=sum(mu(m//t) for t in divs(m) if shift(r,t)==r)
                        if c:full[h].append((c*amp[0],c*amp[1]))
                for h in Vg:check(sm(true[h])==sm(full[h])==add(sm(rot[h]),sm(neg[h])),'exact_primitive_discarded_rotation_split_with_mobius_and_once_count')
                for d in divs(m):
                    if d<m:
                        actual=Counter()
                        for s in range(1,m):
                            for x,w in pops.items():
                                r=L(corr(x,s,3))
                                if (r[0]==1 or r[-1]==2) and period(r)==m:actual[Sigma(r,p,3)]+=w
                        check(all(sm(rot[h])==(actual[h],0) for h in Vg),'primitive_force_removes_all_stabilizer_overcounts')
                        break
    for m in range(5,115):
        for s in range(1,m):
            for q in divs(m):
                if q==m:continue
                coeff=compose(compose({0:-1,q:1},{0:6,1:-1,-1:-1}),{0:-1,s:1})
                v=Counter()
                for i,a in coeff.items():v[i%m]+=a
                support=[j for j,z in v.items() if z]
                check(0<len(support)<=12 and max(abs(v[j]) for j in support)<=32,'uniform_nonzero_primitive_stencil_with_all_coincidences')
                if m%7 or s%5:continue
                T={ (j+w)%m for j in support for w in (-1,0,1)};start=[];taken=set()
                for j in range(m):
                    A={(i+j)%m for i in T}
                    if A.isdisjoint(taken):taken.update(A);start.append(j)
                check(len(start)*(3*len(support))**2>=m,'actual_ngreedy_disjoint_pivots')
    for N in (9,15,21,41):
        for c in range(-32,33):
            if not c:continue
            for b in range(N):check(sum((c*u-b)%N==0 for u in range(N))<=abs(c),'composite_pivot_need_not_be_unit')

if __name__=='__main__':
    image_fibres();physical_loop()
    print(json.dumps({'status':'PASS','checks':dict(sorted(cnt.items())),'scope':'finite arithmetic and actual synthetic-unity position contractions, not the native asymptotic bounds'},sort_keys=True))
