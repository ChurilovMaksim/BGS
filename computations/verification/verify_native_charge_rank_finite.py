"""Finite projective-residue and hook representation controls; not a native asymptotic or a proof of transcendence."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import factorial, prod
import json
import random


def det_rank(matrix, p):
    """Gaussian row operations, rectangular rank and square determinant in F_p."""
    a = [[x % p for x in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    rank, det = 0, 1
    for j in range(cols):
        pivot = next((i for i in range(rank, rows) if a[i][j]), None)
        if pivot is None:
            continue
        if pivot != rank:
            a[pivot], a[rank] = a[rank], a[pivot]
            det = -det
        lead = a[rank][j]
        det = det * lead % p
        inv = pow(lead, -1, p)
        for i in range(rank + 1, rows):
            c = a[i][j] * inv % p
            a[i] = [(x-c*y) % p for x,y in zip(a[i], a[rank])]
        rank += 1
        if rank == rows:
            break
    if rows != cols or rank != rows:
        det = 0
    return det % p, rank


def projective(rng, cnt):
    for p in (1009, 65537):
        for n in range(2, 13):
            for _ in range(3):
                z = rng.sample(range(1, p), n)
                dz = [prod((v-u) % p for u in z if u != v) % p for v in z]
                c = [[pow(v, l, p)*pow(d, -1, p) % p for v,d in zip(z,dz)]
                     for l in range(n-1)]
                assert det_rank(c, p)[1] == n - 1
                assert not any(sum(row) % p for row in c)
                for a,b in [(1,0),(0,0),(n-2,2),(4,1),(-1,2),(n-2,1),
                            (0,-3),(3*(n//2),3),(2,5),(11,-1)]:
                    # Independent direct differentiation of the product of linear factors.
                    j = [[(b*z[l]*pow((v-z[l]) % p,-1,p)) % p if i!=l else
                           (a-b*sum(v*pow((v-u) % p,-1,p) for u in z if u!=v)) % p
                           for l in range(n)] for i,v in enumerate(z)]
                    assert all((sum(row)-a+b*(n-1)) % p == 0 for row in j)
                    for l,row in enumerate(c):
                        for h in range(n):
                            assert (sum(row[i]*j[i][h] for i in range(n))
                                    -(a-b*l)*row[h]) % p == 0
                            cnt["intertwining_entries"] += 1
                    h = [[(j[i][l] - j[-1][l]) % p for l in range(n-1)]
                          for i in range(n-1)]
                    values = [(a-b*l) % p for l in range(n-1)]
                    assert det_rank(h,p)[1] == sum(s != 0 for s in values)
                    for x in range(n+1):
                        shifted = [[(x if i==l else 0)-h[i][l]
                                    for l in range(n-1)] for i in range(n-1)]
                        assert det_rank(shifted,p)[0] == prod(x-v for v in values) % p
                        cnt["characteristic_polynomial_evaluations"] += 1
                    cnt["projective_jacobians"] += 1


def sign(seq):
    return (-1)**sum(x>y for i,x in enumerate(seq) for y in seq[i+1:])


def facet(I):
    return {I[:k]+I[k+1:]: (-1)**k for k in range(len(I))}


def hooks(cnt):
    # Explicit alternating sum on wedge coordinates in the ambient N-space:
    # A_I v_J=m! <v_I,v_J> v_I for a generating set v_J, in signed integers.
    for n in range(2,8):
        for m in range(1,n):
            sites = range(n)
            for I in combinations(sites,m+1):
                vi = facet(I)
                perms=[(dict(zip(I,ids)),sign(ids)) for ids in permutations(I)]
                for J in combinations(sites,m+1):
                    if n-1 not in J:
                        continue
                    vj = facet(J)
                    scale=factorial(m)*sum(vi.get(s,0)*v for s,v in vj.items())
                    result=Counter()
                    for phi,sg in perms:
                        for s,v in vj.items():
                            image=tuple(phi.get(i,i) for i in s)
                            result[tuple(sorted(image))] += sg*v*sign(image)
                    assert all(result[s] == scale*vi.get(s,0) for s in set(result)|set(vi))
                    cnt["integer_hook_projector_columns"] += 1


def csub(u,v): return u[0]-v[0], u[1]-v[1]
def cmul(u,v): return u[0]*v[0]-u[1]*v[1], u[0]*v[1]+u[1]*v[0]
def conj(u): return u[0], -u[1]
def cprod(items):
    ans = (Q(1),Q(0))
    for x in items:
        ans = cmul(ans, x)
    return ans


def circle(rng,cnt):
    for n in range(2,14):
        for _ in range(12):
            values = [Q(t,7) for t in rng.sample(range(-53,54), n)]
            z = [((1-t*t)/(1+t*t),2*t/(1+t*t)) for t in values]
            assert all(cmul(w,conj(w))==(1,0) for w in z)
            xi=cprod(z)
            for w in z:
                dz=cprod(csub(w,u) for u in z if u!=w)
                mon=cprod([xi]+[w]*(n-2))
                rhs=((-1)**(n-1)*dz[0],(-1)**(n-1)*dz[1])
                assert cmul(conj(dz),mon)==rhs
                assert cprod([dz,conj(dz)])[0]>0
                cnt["gaussian_rational_circle_conjugations"] += 1
    # Even antipodal rectangle, exact rational circle points, nonclock.
    def rectangle(z):
        return [(Q(1),Q(0)),(Q(-1),Q(0)),z,(-z[0],-z[1])]
    for t in (Q(1,5),Q(2,7),Q(3,8),Q(4,11)):
        z=rectangle(((1-t*t)/(1+t*t),2*t/(1+t*t)))
        weights = []
        for v in z:
            p=cprod(csub(v,u) for u in z if u!=v)
            weights.append(1/cmul(p,conj(p))[0])
        assert len(set(weights)) == 1
        cnt["even_rectangle_counterexamples"] += 1


def valuation_classes(cnt):
    # TRACE826 §§3.1–3.2 input table, verify extraction not the source's p-adic gluing.
    p = 41
    sd = [7,7,6,6,6,5,5,5,4,4,4,3,3,3,2,2,2,1,1,1,0]
    md = [8,8,9,9,9,10,10,10,11,11,11,12,12,12,13,13,13,14,14,15,15]
    all_classes=set()
    for n in range(1,36):
        den=40*p**(n-1)
        nums={2+s for s in sd}|{p**j+m+1 for j in range(1,n) for m in md}
        vals={Q(x,den) for x in nums}
        assert len(vals)==8*n and min(vals)>0 and max(vals)<1
        assert all(x%p for x in nums) and vals.isdisjoint(all_classes)
        all_classes |= vals
        cnt["tower_valuation_classes_extracted"] += len(vals)
    # Without permutation symmetry, a nonzero balanced charge on a nonconstant
    # determinant-one one-parameter family can vanish identically.
    assert sum((-5,4,1)) == 0 and sum((1,2,-3))==0
    assert sum(a*b for a,b in zip((-5,4,1),(1,2,-3)))==0
    cnt["missing_symmetry_counterexamples"] += 1


def main():
    rng = random.Random(202612290758)
    cnt = Counter()
    projective(rng,cnt)
    hooks(cnt)
    circle(rng,cnt)
    valuation_classes(cnt)
    print(json.dumps({"result":"PASS","counts":dict(sorted(cnt.items())),
                      "boundary":"Finite algebra, not Galois, transcendence, W6, V limit or Sine2."},
                      indent=2,sort_keys=True))


if __name__ == "__main__":
    main()
