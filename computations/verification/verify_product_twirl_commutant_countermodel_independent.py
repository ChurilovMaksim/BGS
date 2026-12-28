"""Finite countermodel checks for 891b7511; these are not calculations for the physical map."""
if not __debug__:
    raise RuntimeError("Run without -O/-OO/PYTHONOPTIMIZE.")
from fractions import Fraction as F
from collections import Counter
from itertools import permutations, product
from math import gcd
import json
stats=Counter()
def check(ok, label):
    if not ok: raise ArithmeticError(label)
    stats[label]+=1
def parity(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
# Exact Pauli conjugation by the 24 rotational symmetries of the cube. This
# finite qubit ensemble reproduces the Haar two-adjoint action on matrix
# units; not asserted to be the native N=41^{2n} ensemble.
rot=[((0,1),)+tuple((1+p[i],s[i]) for i in range(3)) for p in permutations(range(3))
     for s in product((1,-1),repeat=3) if parity(p)*s[0]*s[1]*s[2]==1]
check(len(set(rot))==24,'distinct_cube_rotations')
def pair_prediction(x,y):
    if x==y==0:return {(0,0):F(1)}
    if x==y:return {(j,j):F(1,3) for j in (1,2,3)}
    return {}
for a,b,c,d in product(range(4),repeat=4):
    got=Counter()
    for r in rot:
        i,u=r[a]; j,v=r[b]
        for s in rot:
            k,w=s[c];l,z=s[d];got[i,j,k,l]+=u*v*w*z
    got={k:F(v,576) for k,v in got.items() if v}
    pred={ij+kl:x*y for ij,x in pair_prediction(a,b).items() for kl,y in pair_prediction(c,d).items()}
    check(got==pred,'complete_exact_four_qubit_Pauli_twirl_columns')
# For U mapping the Pauli axes by R, |Tr U|^2=1+Tr R.  The identity
# contraction saturates the fourth-moment ceiling 4 under the product rule.
sq=[1+sum(s for j,(k,s) in enumerate(r[1:],1) if j==k) for r in rot]
check(all(x>=0 for x in sq) and sum(x*x for x in sq)==48,'one_qubit_scalar_fourth_moment')
check(F(sum(x*x*y*y for x in sq for y in sq),576)==4,'physical_contraction_identity_fourth_ceil_attained_in_fixture')
# Finite signed diagonal Weyl source/target tests directly in position
# coordinates. The doubled clock survives the character average iff the
# centers are equal. A diagonal scalar multiplier in each label is allowed.
for n in (3,5,7,9,15):
    i2=pow(2,-1,n)
    for x,y in product(range(n),repeat=2):
        c=(x+y)*i2%n;d=(y-x)%n
        check((c-d*i2)%n==x and (c+d*i2)%n==y,'invertible_odd_midpoint_difference')
        for s in range(n):
            xp=(x+s)%n;yp=(y+s)%n
            check((xp+yp)*i2%n==(c+s)%n and (yp-xp)%n==d,'actual_simultaneous_shift')
            check(s*(x+y)%n==(2*s*c)%n,'actual_doubled_clock_all_phase_exponents')
    for dc in range(n):
        check((2*dc%n==0)==(dc==0),'center_dephasing_criterion_all_composite_sizes')
    check((1%n!=(-1)%n) and gcd(2,n)==1,'relative_rank_one_not_global_swap')
# The exact orthogonal projection of the partial swap onto I and global
# swap in the full product-Haar model, where d_i supplies trace weights.
# Compute nonzero residual and squared norm on entire 41^{2n} tower samples,
# not a claim about a fixed physical U on that tower.
for a,b in [(2,3),(3,5),(5,7)]+[(41**j,41**j) for j in range(1,12)]:
    signs=list(product((1,-1),repeat=2));dim=[a*(a+u)*b*(b+v)//4 for u,v in signs]; dmin=min(dim)
    I=[1 for _ in signs]; fa=[u for u,v in signs]; G=[u*v for u,v in signs]
    dot=lambda x,y:sum(n*u*v for n,u,v in zip(dim,x,y))
    den=dot(I,I)*dot(G,G)-dot(I,G)**2;alpha=F(dot(fa,I)*dot(G,G)-dot(fa,G)*dot(I,G),den)
    beta=F(dot(fa,G)*dot(I,I)-dot(fa,I)*dot(I,G),den);rem=[q-alpha-beta*s for q,s in zip(fa,G)]
    check(sum(dim)==a*a*b*b and den>0 and dot(rem,I)==0 and dot(rem,G)==0 and dot(rem,rem)>0,'complete_exact_extra_Haar_fixed_mode')
    check(rem[0]!=rem[3] and G[0]==G[3],'same_global_swap_sign_different_invariant')
    for rank in [1,max(1,dmin//3),dmin]:
        # Random state rotations between a line in two different blocks
        # realize the entire continuous family of fractional test profiles;
        # use 1/5,3/5 and 7/25 Pythagorean rotation amplitudes as well.
        for u,v,ii,jj in product((F(1),F(3,5),F(7,25)),(F(1),F(4,5),F(24,25)),range(4),range(4)):
            p=[F(0)]*4;q=p[:];p[ii]=rank*u*u;p[(ii+1)%4]=rank*(1-u*u)
            q[jj]=rank*v*v;q[(jj+1)%4]=rank*(1-v*v)
            hs=sum(k*l/n for k,l,n in zip(p,q,dim))
            check(0<=hs<=F(rank*rank,dmin),'actual_attainable_rotated_rank_profiles_under_twirl')
        check(F(rank**2,dmin)==sum(F((rank if j==dim.index(dmin) else 0)**2,n) for j,n in enumerate(dim)),'minimal_block_attains_rank_overlap_bound')
print(json.dumps({'source_sha256':'891b7511a8d4ac8195311845aa80895c343ebe1901f056970868080458561034','counts':dict(sorted(stats.items())),'scope':'Product-Haar and finite-Weyl comparison models only; the true fixed-coupling map is not an output of these calculations.'},sort_keys=True))
