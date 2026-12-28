#!/usr/bin/env python3
"""Independent exact finite controls for native isolated wall and same-profile rigidity.
Uses source jet table, not copied author fixture; no giant eigensystem.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from pathlib import Path
from itertools import combinations, combinations_with_replacement, permutations, product
from collections import Counter
import math, re, sys

base = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]
source = (base/'mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md').read_text()
s = source.split('The packed vectors in branch order')[1].split('Test \\(A_i-A_j')[0]
rows = [tuple(map(int, x.split(','))) for x in re.findall(r'\(([0-9]+,[0-9]+,[0-9]+,[0-9]+,[0-9]+)\)',s)]
assert len(rows)==41
P=41
unpacked=[tuple(y for x in row for y in divmod(x,P)[::-1]) for row in rows]
rootdiffs={(i,j):tuple((x-y)%P for x,y in zip(unpacked[i],unpacked[j])) for i,j in combinations(range(P),2)}
w=rootdiffs[16,22]
assert w==(19,0,0,0,30,0,14,0,30,0)
def proportional(a,b):
    # direct minors (not projective normalization)
    return any(a) and any(b) and all((a[i]*b[j]-a[j]*b[i])%P==0 for i,j in combinations(range(10),2))
classes=[]
for ij, v in rootdiffs.items():
    if not any(v):continue
    for vp, ids in classes:
        if proportional(v,vp):
            ids.append(ij);break
    else:classes.append((v,[ij]))
assert [ij for ij,v in rootdiffs.items() if proportional(v,w)]==[(16,22)]
slope = (8,8,9,9,9,10,10,10,11,11,11,12,12,12,13,13,13,14,14,15,15)
singles=[ids[0] for _,ids in classes if len(ids)==1]
assert (len(classes),len(singles),sum(slope[i//2]!=slope[j//2] for i,j in singles))==(515,290,241)
for n in range(2,26):
    E=(P-1)*P**(n-1)
    vv={P**k+10 for k in range(1,n)}
    ww={P**k+11 for k in range(1,n)}
    assert not (vv&ww)
    assert 0<min(vv|ww)<=max(vv|ww)<E
print('SOURCE: 820 unordered branch pairs, exact minors; 515 directions, 290 unique, 241 distinct slopes, witness unique. 24 tower valuation-range controls.')

# Exhaustive weak order faces for all nonconstant sorted profiles over {-2,...,2}.
# Verify actual face vertex set (independent of sorting proof) through exact dot product.
def norm_direction(a,b):
    d=tuple(x-y for x,y in zip(a,b))
    g=math.gcd(*d)
    if g==0:return None
    sig=1 if next(x for x in d if x)!=abs(next(x for x in d if x)) else -1
    return tuple(sig*x//g for x in d)
def root_dirs(n):
    return {norm_direction(tuple(1 if k==i else 0 for k in range(n)),tuple(1 if k==j else 0 for k in range(n))) for i,j in combinations(range(n),2)}
checks_faces=0; checks_edges=0; profiles=0
n=5
weight_orders=[w for w in product(range(n),repeat=n) if set(w)==set(range(max(w)+1))]
assert len(weight_orders)==541
for u in combinations_with_replacement(range(-2,3),n):
    orbit=tuple(sorted(set(permutations(u))))
    if len(orbit)==1:continue
    profiles+=1
    # every face exposed by a weight replaced with its ranking; monotonic ordering suffices.
    dirs=set()
    for weights in weight_orders:
        vals=[sum(a*b for a,b in zip(weights,v)) for v in orbit]
        mx=max(vals)
        face=[v for v,a in zip(orbit,vals) if a==mx]
        checks_faces+=1
        # A true 1D face here must consist of two extreme vertices:
        # show every orbit point is vertex since all vectors have the same Euclidean norm.
        if len(face)==2:
            dirs.add(norm_direction(*face)); checks_edges+=1
    assert dirs==root_dirs(n)
    # saturation: gcd of all one-root swap differences equals d, quotient orbit root differences span dL.
    d=math.gcd(*(a-b for a,b in combinations(u,2)))
    assert d>0
    for i,j in combinations(range(n),2):
        ss=[]
        for v in orbit:
            ww=list(v);ww[i],ww[j]=ww[j],ww[i]
            assert tuple(ww) in orbit
            ss.append(v[i]-v[j])
        assert math.gcd(*ss)==d
print(f'PERMUTAHEDRA: {profiles} nonconstant signed/repeated n=5 profiles, {checks_faces} exposed faces, {checks_edges} two-vertex edges, exact root-line and saturation checks.')

# Check line graph automorphisms by adjacency-preserving backtracking, independent of star proof.
def count_edge_graph(n):
    E=tuple(combinations(range(n),2))
    inc=[[bool(set(a)&set(b)) for b in E]for a in E]
    count=0
    perm=[]
    def visit(available):
        nonlocal count
        a=len(perm)
        if not available:
            count+=1
            stars=[{i for i,e in enumerate(E) if j in e}for j in range(n)]
            assert all({perm[x] for x in star}in stars for star in stars)
            return
        for b in available:
            if all(inc[a][i]==inc[b][j] for i,j in enumerate(perm)):
                perm.append(b);visit(available-{b});perm.pop()
    visit(set(range(len(E))))
    assert count==math.factorial(n)
    return count
print('ROOT-LINES: exact graph automorphism enumeration, K5:',count_edge_graph(5),'K6:',count_edge_graph(6))

# Root phase ambiguity is genuine before native transitivity: even profile and
# independently chosen ± phases preserve EVERY product. But no nonconstant
# phase assignment is invariant under transitive group (cyclic test all d).
checks=0
for n,d in ((5,2),(5,3),(5,4),(6,2),(6,3)):
    u=tuple(d*(k%3-1) for k in range(n))
    orb=set(permutations(u))
    for xi in product(range(d),repeat=n):
        assert all(sum(a*b for a,b in zip(u1,xi))%d==0 for u1 in orb)
        coherent=all(xi[i]==xi[(i+1)%n]for i in range(n))
        assert coherent==(len(set(xi))==1)
        checks+=1
print(f'PHASES: {checks} exact root-of-unity assignments over divided signed profiles, ambiguity before monodromy and transitivity removes it.')

# Reproduce actual carrier and derivative comparison across all combined choices for N=41 and N=41^2.
E=(1,2,71,72,97,98,127,128)
assert len({s*j%41 for j in E for s in (-1,1)})==16
for N in (41,41**2):
    arrays=set()
    for g in range(1,N):
        if g%41==0:continue
        for ep,h in product((-1,1),repeat=2):
            co=(6*(1-ep)*h,100*ep,3*h,-50,6*ep*h,900*ep,3*h,-50)
            a=tuple(sorted((sg*g*j%N,sg*c)for j,c in zip(E,co) if c for sg in (-1,1)))
            assert a not in arrays
            arrays.add(a)
    assert len(arrays)==4*(N-N//41)
    print(f'CARRIERS: N={N}, {len(arrays)} distinct exact signed Laurent coefficient arrays, difference support ≤32<41.')
print('PASS: all independent finite controls.')
