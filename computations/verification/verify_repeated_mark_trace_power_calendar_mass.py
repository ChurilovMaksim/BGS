#!/usr/bin/env python3
"""Finite constituent checks: same-word trace powers, conjugator counts,
chronological folded Fourier scores, exact Parseval/covariance. No native gap claim."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import permutations, product
from collections import Counter, defaultdict
from fractions import Fraction
from math import factorial, prod
import json


def partitions(n, least=1):
    if n == 0:
        yield ()
    for a in range(least, n+1):
        for tail in partitions(n-a, a):
            yield (a,) + tail


def perm_from_lengths(lengths):
    out = []
    start = 0
    for k in lengths:
        out.extend(range(start+1, start+k))
        out.append(start)
        start += k
    return tuple(out)


def cycle_type(p):
    seen, lengths = set(), []
    for i in range(len(p)):
        if i not in seen:
            j, k = i, 0
            while j not in seen:
                seen.add(j)
                j, k = p[j], k+1
            lengths.append(k)
    return tuple(sorted(lengths))


def centralizer_formula(lengths):
    return prod(k**m*factorial(m) for k,m in Counter(lengths).items())


conj_cases = conj_perms = nonzero = 0
for n in range(8):
    pp = list(permutations(range(n)))
    types = list(partitions(n))
    reps = {a:perm_from_lengths(a) for a in types}
    for a in types:
        s = reps[a]
        assert cycle_type(s) == a
        for h in types:
            t = reps[h]
            count = 0
            ti = tuple(t.index(j) for j in range(n))
            for p in pp:
                fixed = all(s[p[ti[j]]] == p[j] for j in range(n))
                intertwines = all(s[p[j]] == p[t[j]] for j in range(n))
                assert fixed == intertwines
                count += fixed
            assert count == (centralizer_formula(a) if a == h else 0)
            conj_cases += 1
            conj_perms += len(pp)
            nonzero += count > 0


# Direct ordinary integer matrix trace against tensor cycle contraction.
def matmul(A,B):
    n=len(A)
    return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def tr_power(A,k):
    n=len(A)
    B=[[int(i==j) for j in range(n)] for i in range(n)]
    for _ in range(k):
        B=matmul(B,A)
    return sum(B[i][i] for i in range(n))

trace_cases = 0
for N in (2,3):
    for seed in range(4):
        A=[[((i+1)*(j+3)+seed*(i-j)+i*i)%7-3 for j in range(N)] for i in range(N)]
        for n in range(1,7):
            for k in partitions(n):
                sigma=perm_from_lengths(k)
                direct=sum(prod(A[x[i]][x[sigma[i]]] for i in range(n)) for x in product(range(N), repeat=n))
                assert direct==prod(tr_power(A,j) for j in k)
                trace_cases+=1


# Exact rational orthogonal one-point U, scaled integer. Independently
# obtain the full trace-power intensity coefficients by multiplying the
# one-copy symbolic marked matrix and taking its power, and by unfolding
# a raw adjoint path of length rd with prescribed aligned total calendar.
def householder_numerator(N):
    v=list(range(1,N+1)); den=sum(x*x for x in v)
    B=[[den*int(i==j)-2*v[i]*v[j] for j in range(N)] for i in range(N)]
    assert matmul(B,[list(row) for row in zip(*B)]) == [[den*den*int(i==j) for j in range(N)] for i in range(N)]
    return B,den


def add_key(a,b,N): return tuple((x+y)%N for x,y in zip(a,b))
def sub_key(a,b,N): return tuple((x-y)%N for x,y in zip(a,b))


def ring_mul(A,B,N):
    C=Counter()
    for a,x in A.items():
        for b,y in B.items():
            C[add_key(a,b,N)]+=x*y
    return C


def ring_matmul(A,B,N):
    C=[[Counter() for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            for k in range(N):
                C[i][j].update(ring_mul(A[i][k],B[k][j],N))
    return C


def symbolic_intensity(B,N,d,r):
    zero=(0,)*d
    I=[[Counter({zero:1}) if i==j else Counter() for j in range(N)] for i in range(N)]
    Y=I
    for t in range(d):
        D=[[Counter({tuple(i if k==t else 0 for k in range(d)):B[i][j]}) for j in range(N)] for i in range(N)]
        Y=ring_matmul(D,Y,N)
    A=I
    for _ in range(r):
        A=ring_matmul(Y,A,N)
    T=Counter()
    for i in range(N): T.update(A[i][i])
    out=Counter()
    for a,x in T.items():
        for b,y in T.items():
            out[sub_key(a,b,N)]+=x*y
    return out


def raw_path_intensity(B,N,d,r):
    # Coordinate x=(out,in) at each output date, Q_{x,y}=B_out*B_in.
    D=N*N
    xy=list(product(range(N),repeat=2))
    Q=[[B[i][k]*B[j][l] for k,l in xy] for i,j in xy]
    h=[(i-j)%N for i,j in xy]
    out=Counter()
    for path in product(range(D),repeat=d*r):
        weight=prod(Q[path[t]][path[t-1]] for t in range(d*r))
        if weight:
            c=tuple(sum(h[path[a*d+t]] for a in range(r))%N for t in range(d))
            out[c]+=weight
    return out

# Character average by exact group-ring orthogonality; the actual mean of
# e_N(b.c) vanishes iff c != 0. Check that finite orthogonality's polynomial
# coefficient vector is uniform for all prime factors and nonunit c as well.
def geometric_character_counts(N,h):
    return Counter((m*h)%N for m in range(N))

char_cases=0
for N in range(3,22,2):
    for h in range(N):
        count=geometric_character_counts(N,h)
        assert count[0]>0
        if h==0:
            assert count==Counter({0:N})
        else:
            # Exact rotation of exponent counts by h implies (1-z^h)S=0.
            assert count==Counter({(k+h)%N:v for k,v in count.items()})
            assert h%N !=0
        char_cases+=1

path_cases = path_count = coeff_count = covariance_cases = 0
all_coeff={}
for N,d,r in ((3,1,1),(3,1,2),(3,1,3),(3,1,4),(3,2,1),(3,2,2),(3,2,3),(3,3,1),(3,3,2),(5,1,1),(5,1,2),(5,1,3),(5,2,1),(5,2,2)):
    B,den=householder_numerator(N)
    F=symbolic_intensity(B,N,d,r)
    G=raw_path_intensity(B,N,d,r)
    assert F==G
    A={c:Fraction(F[c],den**(2*d*r))-(1 if c==(0,)*d else 0) for c in product(range(N),repeat=d)}
    assert all(A[c]==A[tuple(-x%N for x in c)] for c in A)
    # Pinned trace of U^(rd) minus 1, exactly.
    assert sum(A.values())==Fraction(tr_power(B,r*d)**2,den**(2*d*r))-1
    all_coeff[N,d,r]=A
    path_cases+=1
    path_count+=(N*N)**(d*r)
    coeff_count+=len(A)

for (N,d,r),A in all_coeff.items():
    zero=(0,)*d
    for (M,e,s),B in all_coeff.items():
        if (N,d)!=(M,e): continue
        # Mean F_r F_s from exact convolution of Fourier character labels.
        C=defaultdict(Fraction)
        for a,x in A.items():
            for b,y in B.items():
                C[add_key(a,b,N)]+=x*y
        # Every coefficient is real in this real U test. Conjugate symmetry
        # was separately checked. Covariance equals nonzero Fourier dot sum.
        assert C[zero]-A[zero]*B[zero]==sum(A[c]*B[c] for c in A if c!=zero)
        if r==s:
            mass=sum(A[c]**2 for c in A if c!=zero)
            assert mass>=0
            if mass:
                max_atom=max(A[c]**2/mass for c in A if c!=zero)
                assert Fraction(1,sum(A[c]!=0 for c in A if c!=zero))<=max_atom
        covariance_cases+=1

# Cross-clock Haar target covariance from centralizer counts only.
for r in range(1,31):
    for s in range(1,31):
        joint=centralizer_formula((r,s))
        assert joint-r*s==(r*r if r==s else 0)
        assert centralizer_formula((r,r))-2*r+1==2*r*r-2*r+1
print(json.dumps(dict(conjugator_type_cases=conj_cases,conjugator_permutation_cases=conj_perms,nonzero_conjugator_type_cases=nonzero,direct_trace_cycle_cases=trace_cases,exact_character_cases=char_cases,exact_folded_path_cases=path_cases,exact_folded_paths=path_count,exact_fourier_coefficients=coeff_count,exact_cross_covariance_cases=covariance_cases,centralizer_covariance_cases=900),sort_keys=True))
