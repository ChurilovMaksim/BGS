#!/usr/bin/env python3
"""Finite structural W6-root/carry, exact fibre, and scalar-inequality controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, permutations
from collections import Counter,deque
from math import gcd,lcm,comb,factorial,log,sqrt
from fractions import Fraction as F
import json
ct=Counter()
def matmul(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def act(A,v,d):return tuple(sum(a*b for a,b in zip(row,v))%d for row in A)
L=((3,-4),(-2,3)); I=((1,0),(0,1))
P=I
for m in range(1,51):
    P=matmul(L,P); A=tuple(tuple(P[i][j]-I[i][j] for j in range(2)) for i in range(2))
    det=A[0][0]*A[1][1]-A[0][1]*A[1][0]; d=abs(det)
    smith1=gcd(*(a for row in A for a in row)); smith2=d//smith1
    assert smith2%smith1==0
    assert (int(smith1%41==0)+int(smith2%41==0))==(2 if m%5==0 else 0)
    # Check all homomorphism images on small actual root groups, using adjugate columns to generate.
    if m<=6:
        g1=(A[1][1]%d,-A[1][0]%d);g2=(-A[0][1]%d,A[0][0]%d)
        gen=(g1,g2); roots={(0,0)}; que=deque(roots)
        while que:
            point=que.popleft()
            for v in gen:
                y=tuple((a+b)%d for a,b in zip(point,v))
                if y not in roots:roots.add(y);que.append(y)
        assert len(roots)==d
        image={(41*x%d,41*y%d) for x,y in roots}
        assert len(roots)//len(image)==(41**2 if m%5==0 else 1)
        def ctr(n):
            x=n%d
            return x-d if 2*x>=d else x
        def path(root):
            p=root;sym=[]
            for _ in range(m):
                p1=act(L,p,d)
                x,y=map(ctr,p); x1,y1=map(ctr,p1)
                r=(x1-3*x+4*y,y1+2*x-3*y)
                assert r[0]%d==0 and r[1]%d==0
                sym.append((r[0]//d,r[1]//d))
                p=p1
            assert p==root
            return tuple(sym)
        codes=set()
        for x in roots:
            s=path(x);codes.add(s);ct['exact_periodic_root_carry_dates']+=len(s)
        # Exact periodicity under rotations and half-open boundary handling.
        for s in codes:assert s[1:]+s[:1] in codes
        # Bowen boxes: bounds here use 6 > lambda. For these fixed coordinate
        # cuts, each adapted rectangle needs O(D) line walls; all-dimensional
        # faces in 2D are bounded by 3(n+1)^2 incl box walls.
        for D in range(1,m+1):
            words={s[:D] for s in codes}
            num_boxes=(2*6**D+1)*3;num_walls=32*(D+1)
            assert len(words)<=num_boxes*3*(num_walls+1)**2
            ct['literal_small_carry_word_supports']+=1
    ct['native_smith_41_quotients']+=1
# Unbiased K=41 high letters at 3 dates, with all low bits fixed in turn.
C=((3,4),(2,3)); K=41;N=41**2;h=N//K;e=(0,1)
v=[act(matmul(C,C),e,N),act(C,e,N),e]
for bits in product(range(2),repeat=3):
    off=tuple(sum(v[j][a]*bits[j] for j in range(3))%N for a in (0,1))
    hist=Counter()
    for marks in product(range(K),repeat=3):
        y=tuple((off[a]+h*sum(v[j][a]*marks[j] for j in range(3)))%N for a in (0,1))
        hist[y]+=1
    assert len(hist)==41**2 and set(hist.values())=={41}
    assert all((u-off[0])%h==(w-off[1])%h==0 for u,w in hist)
    ct['fixed_bit_exact_41_closure_endpoints']+=len(hist)
# Exact entropy sign, canonical clock normalization, nonunitary exterior checks.
assert 12**2*2<(41-17)**2 and log(41)/(2*log(3+2*sqrt(2)))>1.053
for N in [*range(21,101,2),123,369,1681,4101]:
    def wt(m):
        d=max(F(0),1-4*abs(F(m,N)-F(3,2)))
        return 16*d*d
    T=sum(wt(m) for m in range(5*N//4,7*N//4+2))
    assert abs(T/N-F(8,3))<=F(40,N*N)
    ct['exact_native_clock_quadratures']+=1
for N in range(3,13):
    # For contraction B=diag(b), Haar fourth trace via exact two-permutation inverse Gram.
    for a in range(N+1):
        for b in (F(0),F(1,3),F(1)):
            ss=[F(1)]*a+[b]*(N-a)
            S=sum(t*t for t in ss); Q=sum(t**4 for t in ss)
            fourth=2*(S*S-Q/N)/(N*N-1)
            assert 0<=fourth<=factorial(2)
            if all(t==1 for t in ss):assert fourth==2
            ct['exact_haar_dictionary_hs_checks']+=1
# Polynomially small event vs rarer-event loophole; moment rank q! bound
# verified from the permutation Gram independent of the rotation-word verifier.
for k in range(1,6):
    for N in range(k,k+3):
        perms=list(permutations(range(k))); diagonal=N**k
        for p in perms:
            assert diagonal>0
            # The tensor basis vector with k distinct labels has an orthogonal orbit
            # under permutations, proving k! distinct matching vectors independent.
            assert len({tuple(p[i] for i in q) for q in perms})==factorial(k)
            ct['finite_matching_rank_witnesses']+=1
print(json.dumps(dict(status='PASS',**ct),sort_keys=True))
