if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
from math import comb, gcd
import hashlib,json
r=Path('/tmp/dirac29_inverse')
repo=Path('/workspace/scratch/2a479c85a6ef/bgs-dirac-current')
doc=r/'native_multilevel_charge_rank_companion.md'
assert hashlib.sha256(doc.read_bytes()).hexdigest()=='e1642c99fbe60f79ca8ce19594a1c7d8dc219557c0aa014397f642ab0c84c784'
src=(repo/'mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md').read_text().splitlines()
def row(key):
    return [int(x) for x in next(l for l in src if l.startswith(key+'&')).split('&')[1:] if x.strip(' \\')!='-' for x in [x.strip(' \\')]]
s,m=row('s_d'),row('m_d')
assert len(s)==len(m)==21 and set(s)==set(range(8)) and set(m)==set(range(8,16))
assert all(i in s[:20] for i in range(1,8))
seen=set()
for n in range(1,65):
    e=40*41**(n-1)
    nums={2}|{2+ss for ss in s[:20]}|{41**j+mm+1 for j in range(1,n) for mm in m}
    fractions={Q(x,e) for x in nums}
    assert len(fractions)==8*n and min(fractions)>0 and max(fractions)<1 and not seen.intersection(fractions)
    assert all(f.denominator%(41**(n-1))==0 and f.denominator%(41**n)!=0 for f in fractions)
    seen.update(fractions)
# Hall's slot criterion via exhaustive representatives in F_2^3, unrelated to actual 41-valuations.
V=tuple(range(1,8))
def add_to_span(W,x):return frozenset(set(W)|{a^x for a in W})
spaces={frozenset({0})}
for v in V: spaces |= {add_to_span(S,v) for S in spaces}
assert len(spaces)==16
def spandim(S):
    A=frozenset({0})
    for v in S:A=add_to_span(A,v)
    return len(A).bit_length()-1
def has_basis(bank):
    def rec(W,b):
        if not b:return True
        return any(rec(add_to_span(W,v),b[1:]) for v in b[0] if v not in W)
    return rec(frozenset({0}),bank)
banks=0
for mslots in [1,2,3]:
    for bank in product(spaces,repeat=mslots):
        hall=all(spandim(set().union(*(bank[i] for i in A)))>=len(A) for l in range(1,mslots+1) for A in combinations(range(mslots),l))
        assert hall==has_basis(bank);banks+=1
# Character of transposition on exterior standard module and separation.
cc=0
for n in range(2,59):
    allc=set()
    for j in range(n):
        pos=comb(n-2,j) if j<=n-2 else 0
        neg=comb(n-2,j-1) if j>=1 else 0
        val=Q(comb(n,2)*(pos-neg),comb(n-1,j))
        assert val==comb(n,2)-n*j and val not in allc
        cc+=1;allc.add(val)
print(json.dumps(dict(doc_sha256=hashlib.sha256(doc.read_bytes()).hexdigest(),true_valuation_source_table=hashlib.sha256((repo/'mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md').read_bytes()).hexdigest(),disjoint_fractional_valuations_n_1_through_64=len(seen),finite_Hall_bank_comparisons=banks,transposition_central_character_cases=cc,scope='independent exact consistency controls; does not redo analytic gluing or physical Galois proof'),sort_keys=True))
