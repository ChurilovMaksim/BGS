#!/usr/bin/env python3
"""Independent exact finite tests for TRACE-2066: affine force
periodicity, character annihilator, same-mask divisor inversion and
multi-site Ward character invariance in genuine raw cat kernels.
Does not numerically infer any asymptotic signed estimate."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from itertools import product
from collections import defaultdict, Counter
from math import gcd
import random,json

def main():
    def force(d,N):
        m=len(d);return tuple((6*d[j]-d[(j-1)%m]-d[(j+1)%m])%N for j in range(m))
    def shift(d,p):
        return d[p:]+d[:p]
    def sub(a,b,N):return tuple((x-y)%N for x,y in zip(a,b))
    def per(d):
        m=len(d);return next(p for p in range(1,m+1) if m%p==0 and shift(d,p)==d)
    def divisors(m):return [p for p in range(1,m+1) if m%p==0]
    def mob(n):
        k=0;p=2
        while p*p<=n:
            if n%p==0:
                n//=p;k+=1
                if n%p==0:return 0
                while n%p==0:n//=p
            p+=1
        if n>1:k+=1
        return (-1)**k
    def hkernel(d):return not any(d)
    rng=random.Random(2066)
    affine_checks=0;primitive_offsets_imprimitive_force=0;mobchecks=0
    for N,m in ((3,2),(3,3),(3,4),(3,6),(5,4),(5,6),(7,4),(9,4),(15,3)):
        all_d=list(product(range(N),repeat=m))
        zero=(0,)*m
        K={d for d in all_d if force(d,N)==zero}
        assert len(K)<=N*N
        F={d:force(d,N) for d in all_d}
        for p in divisors(m):
            fs=[d for d in all_d if shift(F[d],p)==F[d]]
            cosets=defaultdict(list)
            for d in all_d:
                h=sub(shift(d,p),d,N)
                assert (h in K)==(shift(F[d],p)==F[d])
                if h in K:cosets[h].append(d)
                affine_checks+=1
            assert set(fs)=={d for ds in cosets.values() for d in ds}
            assert len(cosets)<=N*N and zero in cosets
            for h,ds in cosets.items():
                assert len(ds)==N**p
                assert (zero in ds)==(h==zero)
                base=ds[0]
                assert all(per(sub(d,base,N))<=p and p%per(sub(d,base,N))==0 for d in ds)
            if p<m:
                primitive_offsets_imprimitive_force+=sum(per(d)==m for d in fs)
        # Arbitrary signed scores and a deterministic same clean/deck-like mask
        # (not required to be positive, period-invariant or even liftable here).
        scores={d:rng.randrange(-3,4)+1j*rng.randrange(-3,4) for d in all_d}
        force_scores=defaultdict(complex)
        for d,c in scores.items():force_scores[F[d]]+=c
        mask={r for r in force_scores if (sum(r)+r[0])%3!=1}
        A={p:sum(c for r,c in force_scores.items() if r in mask and shift(r,p)==r) for p in divisors(m)}
        direct=sum(c for r,c in force_scores.items() if r in mask and per(r)==m)
        assert direct==sum(mob(m//p)*A[p] for p in divisors(m))
        mobchecks+=1
    assert primitive_offsets_imprimitive_force>0

    # Exact cyclotomic polynomial sum reduction, N prime power.
    def cyclo(poly,e,c,N,p):
        d=N//p;e%=N
        if e<(p-1)*d:poly[e]+=c
        else:
            for j in range(p-1):poly[e%d+j*d]-=c
    def clean(x):return {e:c for e,c in x.items() if c}
    # Normalized Fourier l1 cost one for subgroup; directly evaluate
    # integer root sums without complex floating-point.
    orthogonality=0
    for N,p0,m in ((3,3,4),(5,5,3),(9,3,3)):
        G=list(product(range(N),repeat=m))
        for p in divisors(m):
            annih=[v for v in G if all(sum(v[j] for j in range(t,m,p))%N==0 for t in range(p))]
            assert len(annih)==N**(m-p)
            for r in G:
                poly=defaultdict(int)
                for v in annih:cyclo(poly,sum(x*y for x,y in zip(v,r)),1,N,p0)
                assert clean(poly)==({0:len(annih)} if shift(r,p)==r else {})
                orthogonality+=1

    # Raw cat fixed touched-edge insertion histories. Exact phases in
    # cyclic physical position indexing with bare b=-4,a=d=3.
    # Every untouched edge is also bare here; this is a finite fixture
    # for the Ward algebra, not numerical proof of coefficient tail bounds.
    ward_bins=0;ward_nonzero=0
    for N,p0,m in ((3,3,3),(5,5,3),(9,3,2)):
        b=-4;binv=pow(b,-1,N);inv2=pow(2,-1,N)
        paths=list(product(range(N),repeat=m))
        for I in ({0},{0,1},set(range(m))):
            touched={i for i in I}|{(i-1)%m for i in I}
            # Different nonzero shifts and modulation labels on the touched
            # edges on both colors; untouched factors not changed.
            plus=[((j+1)%N,(2*j+1)%N) if j in touched else (0,0) for j in range(m)]
            minus=[((j+2)%N,(j+2)%N) if j in touched else (0,0) for j in range(m)]
            def Hp(j,ins):
                l,k=ins[j];lp,kp=ins[(j-1)%m]
                return (b*k+3*l-lp)%N
            pred=tuple((Hp(j,plus)-Hp(j,minus))%N for j in sorted(I)) # d=y-x
            def phase(path,ins):
                total=0
                for j,(l,k) in enumerate(ins):
                    x=path[j];y=path[(j+1)%m]
                    total+=k*(x+inv2*l)+inv2*binv*(3*(x+l)**2-2*(x+l)*y+3*y*y)
                return total%N
            pp=[phase(x,plus) for x in paths];pm=[phase(y,minus) for y in paths]
            # Uniform arbitrary force characters; several large/modular frequencies.
            vs=[(0,)*m,tuple((N-1-j)%N for j in range(m)),tuple((2*j+1)%N for j in range(m))]
            for v in vs:
                bins=defaultdict(lambda:defaultdict(int))
                total=defaultdict(int)
                for i,x in enumerate(paths):
                    for j,y in enumerate(paths):
                        r=force(sub(y,x,N),N)
                        key=tuple(r[t] for t in sorted(I))
                        ph=(pp[i]-pm[j]+sum(a*c for a,c in zip(v,r)))%N
                        cyclo(bins[key],ph,1,N,p0);cyclo(total,ph,1,N,p0)
                for key,poly in bins.items():
                    q=clean(poly)
                    if key==pred:
                        assert q==clean(total)
                        ward_nonzero+=bool(q)
                    else: assert q=={}, (N,m,I,pred,key,q)
                    ward_bins+=1
    print(json.dumps({"result":"PASS","force_affine_cases":affine_checks,
                      "primitive_offset_imprimitive_force_witnesses":primitive_offsets_imprimitive_force,
                      "mobius_signed_table_checks":mobchecks,
                      "subgroup_character_tests":orthogonality,"ward_bins_checked":ward_bins,
                      "nonzero_selected_ward_bins":ward_nonzero,
                      "scope":"exact finite arithmetic only"},sort_keys=True))

if __name__ == "__main__":
    main()
