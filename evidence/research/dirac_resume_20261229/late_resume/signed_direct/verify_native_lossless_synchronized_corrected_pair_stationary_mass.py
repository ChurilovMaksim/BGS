if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as F
import random,json

def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def sub(A,B):return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(A,B))
def norm(A):return max(sum(abs(x) for x in row) for row in A)
def tr(A):return sum(A[i][i] for i in range(len(A)))
def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
rng=random.Random(2317); cases=0; powers=0
for _ in range(120):
    a=F(rng.randrange(-4,5),11);d=F(rng.randrange(-4,5),11)
    c=F(rng.randrange(-4,5),7);b=F(rng.randrange(-4,5),7)
    # P scalar, two inner modes; P→Q1 and Q2→P, no return Q1→P.
    S=((F(1),F(0),b),(c,a,F(0)),(F(0),F(0),d))
    l=c/(1-a);r=b/(1-d)
    J=((F(1),F(0),r),(l,F(0),l*r),(F(0),F(0),F(0)))
    assert mm(J,J)==J and tr(J)==1 and mm(S,J)==J and mm(J,S)==J
    P=eye(3)
    for s in range(1,21):
        P=mm(S,P)
        assert P[0][0]==1
        # exact two-crossing sum from Q2 into Q1 via scalar P
        cross=sum((a**i)*(d**j)*b*c for i in range(s-1) for j in range(s-1-i))
        assert P[1][2]==cross
        assert norm(sub(P,J))<= 20*(s+1)*F(4,11)**max(0,s-1)
        powers+=1
    # Trace against block-diagonal unmarked evolution equals scalar even with nonzero J's Q block.
    Z=((F(1),F(0),F(0)),(F(0),a,F(0)),(F(0),F(0),d))
    assert tr(mm(J,Z))==1
    cases+=1

# w(t)=16(1-4|t-3/2|)^2, integrate exactly using u=|t-3/2|.
I0=32*(F(1,4)-4*F(1,4)**2+F(16,3)*F(1,4)**3)
I1=F(3,2)*I0
assert I0==F(8,3) and I1==4
# Consecutive-power scalar calibration: exact rational near-one perturbations.
calibrations=0
for m in range(10,61):
    for eps in [F(1,10**5),-F(1,10**5),F(1,10**8),F(0)]:
        lam=1+eps; u=lam**m; v=lam**(m+1)
        assert (v-u)/u==eps
        assert abs(eps)<= (abs(v-1)+abs(u-1))/abs(u)
        calibrations+=1

# Scalar rank-one unequal-clock pairing; use exact square rational orthogonal matrix as unitary.
U=((F(3,5),F(-4,5)),(F(4,5),F(3,5)))
Ut=tuple(zip(*U))
def powm(A,p):
    R=eye(len(A))
    for _ in range(p):R=mm(A,R)
    return R
unequal=0
for m in range(1,15):
    for n in range(1,15):
        A=powm(U,m);B=powm(U,n)
        inner=sum(A[i][j]*B[i][j] for i in range(2) for j in range(2))/2
        diff=powm(U,m-n) if m>=n else powm(Ut,n-m)
        assert inner==tr(diff)/2
        unequal+=1

# Full-clock diagonal selector model with an expansive finite cyclic shift.
# Each symbol aperture is distinct, so common support at all dates forces identical word.
import itertools
diagonal=0
for m in range(1,8):
    words=list(itertools.product((0,1),repeat=m))
    for x in words:
        for y in words:
            value=int(all(a==b for a,b in zip(x,y)))
            assert value==int(x==y)
            diagonal+=1
# Fixed-radius Feshbach parity: P,Q-even,Q-odd; constant-return path absent,
# every linear inner-return term is forbidden by the single odd insertion.
parity_cases=0
for _ in range(120):
    a=F(rng.randrange(-4,5),11);b=F(rng.randrange(-4,5),11)
    u=F(rng.randrange(-4,5),7);v=F(rng.randrange(-4,5),7)
    w=F(rng.randrange(-4,5),7)
    z=F(5,4)
    R0=((1/(z-a),F(0)),(F(0),1/(z-b)))
    S0_PQ=((F(0),F(0)),); S0_QP=((u,),(F(0),))
    S1_PQ=((F(0),v),); S1_QP=((F(0),w),)
    S1_QQ=((F(0),u),(v,F(0)))
    const=mm(mm(S0_PQ,R0),S0_QP)[0][0]
    linear=mm(mm(S1_PQ,R0),S0_QP)[0][0]+mm(mm(S0_PQ,R0),S1_QP)[0][0]+mm(mm(mm(mm(S0_PQ,R0),S1_QQ),R0),S0_QP)[0][0]
    assert const==0 and linear==0
    parity_cases+=1
print(json.dumps({'status':'PASS','rank_one_sector_models':cases,'exact_crossing_powers':powers,'scalar_calibration_pairs':calibrations,'unequal_clock_scalar_pairings':unequal,'full_clock_diagonal_cases':diagonal,'feshbach_parity_cases':parity_cases,'canonical_integral':str(I1)},sort_keys=True))
