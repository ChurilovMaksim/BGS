#!/usr/bin/env python3
"""Exact finite controls for folded support-rank entropy (no nontrivial dependency).
The analytic O((q+1) log(2m)) assertion cannot be shown by a finite sample.
No native physical or random phases are substituted or numerically claimed.
Run: python3 check_folded_support_rank_entropy.py
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import product, permutations
from math import gcd
import json


def matvec(a, x):
    return tuple(sum(u * v for u, v in zip(row, x)) for row in a)


def matmul(a, b):
    return tuple(tuple(sum(u*v for u,v in zip(row, col))
                       for col in zip(*b)) for row in a)


def ident(d):
    return tuple(tuple(int(i == j) for j in range(d)) for i in range(d))


def mpow(a, n):
    b = ident(len(a))
    while n:
        if n & 1:
            b = matmul(b, a)
        a = matmul(a, a)
        n //= 2
    return b


def det(a):
    d=len(a)
    if d == 0:
        return 1
    return sum((-1 if j&1 else 1)*v*det(tuple(tuple(row[l] for l in range(d) if l != j)
                                                    for row in a[1:]))
               for j,v in enumerate(a[0]))


def adj(a):
    d = len(a)
    return tuple(tuple((-1)**(i+j)*det(tuple(tuple(row[t] for t in range(d) if t != i)
                                              for k,row in enumerate(a) if k != j))
                       for j in range(d)) for i in range(d))


def rank_columns(m, cols):
    """Integer minor criterion; independent of any finite-group arithmetic."""
    from itertools import combinations
    for n in range(min(len(m),len(cols)),0,-1):
        for rows in combinations(range(len(m)),n):
            for locs in combinations(cols,n):
                if det(tuple(tuple(m[i][j] for j in locs) for i in rows)) != 0:
                    return n
    return 0


class Periodic:
    def __init__(self, a, m):
        self.a, self.m, self.d = a,m,len(a)
        u=mpow(a,m)
        u=tuple(tuple(v-int(i==j) for j,v in enumerate(row)) for i,row in enumerate(u))
        determinant=det(u)
        assert determinant and abs(det(a))==1
        self.D=abs(determinant)
        self.zero=(0,)*self.d
        self.add=lambda x,y: tuple((xi+yi)%self.D for xi,yi in zip(x,y))
        self.sub=lambda x,y: tuple((xi-yi)%self.D for xi,yi in zip(x,y))
        # Integer generators of (A^m-I)^(-1) Z^d / Z^d; global adjugate sign irrelevant.
        gen=list(zip(*adj(u)))
        seq=[self.zero]
        seen={self.zero}
        for x in seq:
            for v in gen:
                y=self.add(x,v)
                if y not in seen:
                    seen.add(y);seq.append(y)
        assert len(seq)==self.D, (len(seq),self.D)
        self.pts=seq
        self.nxt={x:tuple(t%self.D for t in matvec(a,x)) for x in seq}
        def center(x):
            return tuple(t-self.D if 2*t>=self.D else t for t in x)
        self.center=center
        first={}
        for x in seq:
            n=tuple(y-z for y,z in zip(center(self.nxt[x]),matvec(a,center(x))))
            assert all(t%self.D==0 for t in n)
            first[x]=tuple(t//self.D for t in n)
        self.mask={}
        self.rep={}
        self.per={}
        self.seamed=False
        for x in seq:
            if x in self.rep: continue
            orb=[x]; y=self.nxt[x]
            while y!=x:
                orb.append(y);y=self.nxt[y]
            per=len(orb)
            assert m%per==0
            rep=min(orb)
            for i,z in enumerate(orb):
                self.rep[z]=rep;self.per[z]=per
                self.mask[z]=sum((any(first[orb[(i+j)%per]])<<j) for j in range(m))
                self.seamed|=any(2*t==-self.D for t in center(z))
        assert not self.mask[self.zero]
        self._fold={}

    def iterate(self,x,j):
        for _ in range(j):x=self.nxt[x]
        return x

    def fold(self,g):
        if g not in self._fold:
            assert self.m%g==0
            k=self.m//g
            ans={}
            for x in self.pts:
                y=x; z=self.zero
                for _ in range(k):
                    z=self.add(z,y);y=self.iterate(y,g)
                ans[x]=z
            self._fold[g]=ans
        return self._fold[g]

    def project_dates(self,e,g):
        return {t%g for t in range(self.m) if (e>>t)&1}

    def predicted_dimension(self,g,es,M):
        proj=[self.project_dates(e,g) for e in es]
        return sum(e.bit_count() for e in es)-sum(
            rank_columns(M,[i for i,e in enumerate(proj) if t in e]) for t in range(g))

    def eligible(self,e):
        return [x for x in self.pts if not self.mask[x]&~e]


def scaled_col(member, col, D):
    return tuple(c*t%D for c in col for t in member)


def check_group(T):
    """P onto G_g, exact kernel, exact common-fixed subgroup incl j not=g."""
    m=T.m
    for g in range(1,m+1):
        if m%g: continue
        F=T.fold(g)
        gg={x for x in T.pts if T.iterate(x,g)==x}
        assert set(F.values())==gg
        counts=Counter(F.values())
        assert set(counts.values())=={len(T.pts)//len(gg)}
        for j in range(1,m):
            if gcd(m,j)!=g: continue
            vals=Counter(T.sub(T.iterate(x,j),x) for x in T.pts)
            assert set(vals)=={x for x in T.pts if F[x]==T.zero}
            assert set(vals.values())=={len(gg)}
    return sum(m%g==0 for g in range(1,m+1))


def count_scalar(T,g,E,F):
    folds=T.fold(g)
    a=Counter(folds[x] for x in T.eligible(E))
    b=Counter(folds[x] for x in T.eligible(F))
    return sum(n*b[c] for c,n in a.items())


def independent_phi(T,xs,g,M):
    """Sum across input columns before folding: different order from DP."""
    out=[]
    for row in M:
        comb=tuple(sum(c*x[z] for c,x in zip(row,xs))%T.D for z in range(T.d))
        out.extend(T.fold(g)[comb])
    return tuple(out)


def check_matrices(T):
    m=T.m; full=(1<<m)-1
    mats=[((0,0),),((1,-1),),((2,-4),),((1,1),(2,2)),((1,1),(1,-1)),
          ((1,0,1),(0,1,1)),((2,0,-1),(1,3,2))]
    tests=0
    for g in range(1,m+1):
        if m%g:continue
        for ii,M in enumerate(mats):
            r=len(M[0]);s=len(M)
            for es in [tuple(0 if i%2 else 1 for i in range(r)),
                       tuple((full>>(i%2+1)) if i%3 else (full//3|1) for i in range(r)),
                       (full,)*r]:
                domains=[T.eligible(e) for e in es]
                total=1
                for dom in domains:total*=len(dom)
                if total>25000:continue
                ans=Counter(independent_phi(T,xs,g,M) for xs in product(*domains))
                zero=(0,)*(s*T.d)
                dp=Counter({zero:1})
                for dom, col in zip(domains,zip(*M)):
                    projected=Counter(scaled_col(T.fold(g)[x],col,T.D) for x in dom)
                    new=Counter()
                    for x,n in dp.items():
                        for y,n1 in projected.items():new[T.add(x,y)]+=n*n1
                    dp=new
                assert dp==ans and ans[zero]>=1
                D=T.predicted_dimension(g,es,M)
                assert 0<=D<=sum(e.bit_count() for e in es)
                fullR=rank_columns(M,list(range(r)))
                if not any(es):
                    assert ans==Counter({zero:1}) and D==0
                if all(e==full for e in es):
                    assert D==r*m-g*fullR
                    assert len(set(ans.values()))==1
                if fullR==0:
                    assert ans==Counter({zero:total})
                tests+=1
    return tests


def direct_pair_test(T):
    if T.D>240:return 0
    m=T.m; full=(1<<m)-1
    off={e:T.eligible(e) for e in range(full+1)}
    ans=0
    for j in range(1,m):
        g=gcd(j,m)
        ker={T.sub(T.iterate(y,j),y) for y in T.pts}
        for E in [0,1,full//3,full]:
            for F in [0,1,full//2,full]:
                raw=sum(T.sub(b,a) in ker for a in off[E] for b in off[F])
                assert raw==count_scalar(T,g,E,F)
                proj=T.project_dates(E|F,g)
                assert T.predicted_dimension(g,(E,F),((1,-1),))==E.bit_count()+F.bit_count()-len(proj)
                ans+=1
    return ans


def nonclosed_example(T):
    for x in T.pts:
        for y in T.pts:
            E=T.mask[x]|T.mask[y]
            z=T.sub(x,y)
            if T.mask[z]&~E:
                return dict(m=T.m,denominator=T.D,a=x,b=y,mask1=T.mask[x],mask2=T.mask[y],
                            difference_mask=T.mask[z],source_mask=E)
    return None


def geometric_example(T):
    # Independent rooted enumeration and compatibility/fiber grouping for (4).
    m=T.m;g=m//2;E=(1<<0)|(1<<g)
    eligible=set(T.eligible(E))
    Or={T.rep[a] for a in eligible if a!=T.zero}
    rot={z for z in T.pts if T.rep[z] in Or}
    nxtg={y:T.iterate(y,g) for y in T.pts}
    filtered=0; raw=0; concrete=None; chosen={}
    for y in T.pts:
        y2=nxtg[y]
        for a in eligible:
            x=T.sub(y,a); b=T.sub(y2,x)
            if b not in eligible:continue
            raw+=1
            if (a==T.zero or b==T.zero or T.rep[a]==T.rep[b] or
                T.per[x]!=m or T.per[y]!=m or T.rep[x]==T.rep[y]):continue
            filtered+=1
            geo=(T.rep[x],T.rep[y])
            chosen[geo]=(x,y)
            if not concrete:concrete=dict(x=x,y=y,a=a,b=b,labelA=T.rep[a],labelB=T.rep[b])
    gg=sum(T.iterate(z,g)==z for z in T.pts)
    assert raw==gg*count_scalar(T,g,E,E)
    assert 0<len(chosen)<=filtered<=m*m*len(chosen)
    for (x,y) in chosen:
        labels={T.rep[T.sub(T.iterate(y,t),x)] for t in range(m) if T.sub(T.iterate(y,t),x) in rot}
        assert len(labels)>=2
    return dict(m=m,D=T.D,g=g,calendar=E,all_compat_by_roots=raw,
                qualifying_distinct_primitive_roots=filtered,distinct_ordered_geometric_pairs=len(chosen),
                example=concrete)


def sign_check():
    """Exact fair-sign average verifying the real part of (5), not time randomization."""
    labels=['a','b','c','d']
    cases=[(('a',),-4),(('b',),2),(('b','c'),-7),(('b','a','c'),3),
           (('c','a'),11),(('a','d','c','b'),-5)]
    tot=0;best=None
    for signs in product([-1,1],repeat=len(labels)):
        sign=dict(zip(labels,signs));groups=Counter()
        for js,z in cases:
            selected=max(js,key=lambda j:sign[j]*z)
            groups[selected]+=z
        f=sum(n*sign[j] for j,n in groups.items())
        v=sum(abs(n) for n in groups.values())
        assert v>=f
        tot+=f;best=v if best is None else max(best,v)
    exact=sum(Fraction((2**len(js)-2)*abs(z),2**len(js)) for js,z in cases)
    assert Fraction(tot,16)==exact
    assert exact>=Fraction(sum(abs(z) for js,z in cases if len(js)>=2),2)
    return dict(expected_marked_real_part=str(exact),best_grouped_norm=best)


def main():
    native=((3,-4),(-2,3));cat=((2,1),(1,1));negative=((-2,-1),(-1,-1))
    fib=((1,1),(1,0));cubic=((0,0,1),(1,0,1),(0,1,0))
    block=((2,1,0,0),(1,1,0,0),(0,0,1,-1),(0,0,-1,2))
    divs=mats=pairs=0;seams=0;bad=None;examples={};pts=0;max2=0
    for A,clocks in [(native,(1,2,3,4,6)),(cat,(2,3,4)),(negative,(2,3,4)),
                      (fib,(2,3,4,5,6)),(cubic,(3,4,5,6,7,9)),(block,(2,3))]:
        for m in clocks:
            T=Periodic(A,m);pts+=T.D
            divs+=check_group(T);pairs+=direct_pair_test(T)
            if T.D<=70:mats+=check_matrices(T)
            seams+=int(T.seamed)
            if bad is None and T.D<=240:bad=nonclosed_example(T)
            if A==native:
                # A nonprimitive coefficient 2 has rational rank one, not zero.
                tors=sum(all(2*c%T.D==0 for c in x) for x in T.pts)
                assert 1<=tors<=2**T.d
                assert T.predicted_dimension(m,((1<<m)-1,),((2,),))==0
                max2=max(tors,max2)
                if m==4:examples['native_distinct_labels']=geometric_example(T)
                if m==6:
                    g=3;r=(1<<0)|(1<<3);d=(1<<0)|(1<<1)
                    dr=T.predicted_dimension(g,(r,r),((1,-1),))
                    dd=T.predicted_dimension(g,(d,d),((1,-1),))
                    cr=count_scalar(T,g,r,r);cd=count_scalar(T,g,d,d)
                    assert (dr,dd)==(3,2) and cr>cd
                    examples['same_length_different_fold']=dict(m=m,g=g,repeated_count=cr,dispersed_count=cd,
                                                               repeated_dimension=dr,dispersed_dimension=dd)
    assert bad is not None and seams>0
    examples.update(nonclosure_witness=bad,sign_control=sign_check())
    print(json.dumps(dict(ok=True,periodic_points_across_clocks=pts,
                          divisor_checks=divs,direct_mixed_scalar_checks=pairs,
                          exact_full_histogram_matrix_checks=mats,seam_hitting_systems=seams,
                          largest_native_2_torsion=max2,controls=examples),
                     sort_keys=True,indent=2))


if __name__=="__main__":
    main()
