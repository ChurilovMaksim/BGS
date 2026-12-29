if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
from itertools import combinations_with_replacement
from math import comb
from hashlib import sha256
import json
here=Path(__file__).parent
p=41
root=Path('/workspace/scratch/2a479c85a6ef/bgs-dirac-current/mathematics/fixed-map')
source=(root/'physical_native_41_late_clock_gaussian_plateau.md').read_text().splitlines()
def row(key):return [int(x) for x in next(l for l in source if l.startswith(key+'&')).split('&')[1:] if x.strip(' \\')!='-' for x in [x.strip(' \\')]]
s,m=row('s_d'),row('m_d'); assert len(s)==len(m)==21; pairs=set(zip(s,m)); assert {(i,15-i) for i in range(8)}<=pairs
H=sha256((here/'native_cubic_multidigit_rank_floor.md').read_bytes()).hexdigest()
assert H=='c46c1b4a6dff3c9112cf3fd92d03b5758cfb0788a6ee3f69a215b5f1afd81e08'
lo=[2,3,4,5,6,7,8,9]; all_count=0; sorted_tests=0; first=[]
for n in range(1,33):
 e=40*p**(n-1); Qs=[p**j for j in range(1,n)]
 old=set(lo)|{q+t+1 for t in m for q in Qs};assert len(old)==8*n
 quad={a+b-t for a,b in combinations_with_replacement(Qs,2) for t in range(1,8)}
 cub={a+b+c-t for a,b,c in combinations_with_replacement(Qs,3) for t in range(16,24)}
 assert (len(quad),len(cub))==(7*comb(n,2),8*comb(n+1,3));
 assert not (quad&old or cub&old or quad&cub); nums=old|quad|cub
 assert all(0<u<e and u%p for u in nums); all_count+=len(nums)
 if n<=5:first.append(len(nums))
 if n<=12:
  for a,b,c in combinations_with_replacement(Qs,3):
   assert (a+b+c)//p<41**(n-1) and (a+b)//p<41**(n-1)
   for s0,m0 in pairs:
    val=a+b+c-3-2*s0-m0
    if c>b: assert val<2*c-2-s0 and a+b<=2*(c//p)
    if c==b>a: assert val<3*c-3-2*s0-m0
    if a<b: assert b-1+a-1-2*s0-m0<2*b-2-2*s0-m0 and a-1-2*s0-m0<a-s0
    sorted_tests+=1
assert first==[8,31,77,154,270]
# Direct finite first-join polynomials in F_41[T], incl. both open endpoints. For k=0,1,2,
# kth derivatives of (T+a)^4 at zero. Differences (2nd across first derivative and 3rd across root)
# certify that disregarding endpoints can break the second-derivative comparison.
def f(a,k):return (1 if a>0 else 0)*[1,4,12][k]*a**(4-k)-(1 if a<40 else 0)*[1,4,12][k]*(a+1)**(4-k)
def D(fn,j):return sum((-1)**(j-i)*comb(j,i)*fn(i) for i in range(j+1))
assert D(lambda a:f(a,2),1)==-24
assert D(lambda a:f(a,1),2)%41==(-24)%41
assert D(lambda a:f(a,0),3)%41==(-24)%41
for a in range(41):
 assert f(a,0)%41==(a**4-(a+1)**4)%41 and f(a,1)%41==4*(a**3-(a+1)**3)%41
for degree in range(3,150):
 assert degree*(degree-1)==2*(comb(degree-1,2)+(degree-2)+1)
for s0,m0 in pairs:
 assert 80-7*s0>40-2*s0-m0 and 40-2*s0>40-2*s0-m0 and 40-2*s0>0
print(json.dumps(dict(frozen_sha256=H,actual_branch_pairs=sorted(pairs),first_five=first,distinct_valuation_representatives_through_n32=all_count,mixed_errormargin_cases_through_n12=sorted_tests,edge_endpoint_residue_cases=2*41,companion_derivative_identity_degrees=147,scope='exact arithmetic consistency; analytic Schur estimates read directly, not computationally reproved'),sort_keys=True))
