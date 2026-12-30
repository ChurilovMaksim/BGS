#!/usr/bin/env python3
"""Finite exact controls, not evidence by simulation of an asymptotic BGS law.

Only Python's standard library. Exits unconditionally in optimized modes.
Use --json for a canonical deterministic receipt. All toy matrices are rational.
"""
import sys
if not __debug__ or sys.flags.optimize:
    raise SystemExit('refuses optimized Python: exact control checks must be enabled')
import argparse
import itertools as it
import json
from fractions import Fraction as F
from random import Random
from collections import Counter

R=Random(5194227)
C=Counter()

def check(cond, key):
    if not cond:
        raise ArithmeticError(key)
    C[key]+=1

# Product-reduction by the free-product normal form, rather than a projection
# expectation formula. Compute the identity fibre and both character sums.
for J,K in it.product([2,3,4,5,7,9],repeat=2):
    count=0
    for a,b,c,d in it.product(range(J),range(K),range(J),range(K)):
        w=[]
        for g,v,M in [('u',a,J),('v',b,K),('u',c,J),('v',d,K)]:
            if not v: continue
            if w and w[-1][0]==g:
                v=(w.pop()[1]+v)%M
            if v: w.append((g,v))
        if not w:
            count+=1
            check((a+c)%J==(b+d)%K==0,'all_character_phases_on_identity_fibre')
        C['reduced_free_quartets']+=1
    p,q=F(1,J),F(1,K)
    check(F(count,J**2*K**2)==p*p*q+p*q*q-p*p*q*q,'coarse_free_projection_moment')

# Compute actual prime-power split periods and ranks by cycling a native
# dilation at n<=3. At deeper levels use the closed population (not a matrix).
for n in range(1,4):
    N=41**n; T=5*N//41
    s2=next(k for k in range(17,N,41) if k*k%N==2)
    lam=(3+2*s2)%N
    unseen=set(range(N)); lens=[]
    while unseen:
        start=next(iter(unseen)); i=start; size=0
        while i in unseen:
            unseen.remove(i); size+=1; i=i*lam%N
        check(i==start,'native_dilation_cycle_closes'); lens.append(size)
    actual=[0]*T
    for ell in lens:
        check(T%ell==0,'native_cycle_divides_period')
        for s in range(0,T,T//ell): actual[s]+=1
    check(sum(actual)==N and sum(d*d for d in actual)*5==42*N-37,'actual_native_square_rank')
    for s,ds in enumerate(actual):
        coeff=int(s==0)
        for j in range(n): coeff+=8*(s%41**j==0)
        check(ds==coeff,'native_eigenphase_rank_per_label')
for n in range(1,33):
    N=41**n;T=5*N//41
    profile=Counter({8*n:4,8*n+1:1})
    for j in range(n-1): profile[8*(1+j)] += T//41**j-T//41**(j+1)
    check(sum(profile.values())==T and sum(k*v for k,v in profile.items())==N,'deep_rank_marginals')
    check(5*sum(k*k*v for k,v in profile.items())==42*N-37,'deep_rank_square')
    for power in [2,3,4,5,8]:
        allrank=sum(k**power*v for k,v in profile.items())
        for D in [8,16,24,32,8*n]:
            tail=sum(k**power*v for k,v in profile.items() if k>D)
            check(0<=tail<=allrank,'rank_tail_controls')

def eye(n): return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def transpose(a): return list(map(list,zip(*a)))
def mul(a,b):
    bt=transpose(b)
    return [[sum(x*y for x,y in zip(row,col)) for col in bt] for row in a]
def diagonal_sum(a): return sum(a[i][i] for i in range(len(a)))
def power(a,t):
    if t<0:return power(transpose(a),-t)
    out=eye(len(a)); base=a
    while t:
        if t%2:out=mul(out,base)
        t//=2
        if t: base=mul(base,base)
    return out

def orth(n,pairs):
    Q=eye(n)
    for i,j,flip in pairs:
        a,b=(F(3,5),F(4,5)) if not flip else (F(5,13),F(-12,13))
        xi,xj=Q[i],Q[j]
        Q[i]=[a*x-b*y for x,y in zip(xi,xj)]
        Q[j]=[b*x+a*y for x,y in zip(xi,xj)]
    return Q

def setpart(n,kind):
    if kind==0: return [[i] for i in range(n)]
    if kind==1: return [list(range(0,n,2)),list(range(1,n,2))]
    if kind==2: return [list(range(n-1)),[n-1]]
    return [list(range(n))]

def Fblocks(M,rows,cols):
    # tr[(P_t U P_s U* P_t)^2] from the actual row Gram entries.
    return sum(sum(M[i][j]*M[k][j] for j in s)**2 for t in rows for s in cols for i in t for k in t)

def overlap(M,blocks):
    return [[sum(M[i][j]**2 for i in t for j in s) for s in blocks] for t in blocks]

def lift(M,blocks,k):
    # Explicit product-basis tensor projector indices, independent of the
    # block-trace factorization. Sum of squared entries of S W^m S.
    support=[x for s in blocks for x in it.product(s,repeat=k)]
    val=F(0)
    for x in support:
        for y in support:
            p=F(1)
            for i,j in zip(x,y): p*=M[i][j]
            val+=p*p
    return val

for n in [3,4,5,7]:
    shift=[[F(int(i==(j+1)%n)) for j in range(n)] for i in range(n)]
    V=orth(n,[(i,(i+1)%n,i%2) for i in range(n)])
    U=mul(mul(V,shift),transpose(V))
    check(power(U,n)==eye(n),'exact_dense_revival_countermodel')
    for kind in (0,1,2):
        blocks=setpart(n,kind); ranks=list(map(len,blocks)); Kvals=[]
        for m in range(0,n):
            M=power(U,m); S=overlap(M,blocks); cells=[(t,s,v) for t,row in enumerate(S) for s,v in enumerate(row)]
            check(list(map(sum,S))==ranks and list(map(sum,transpose(S)))==ranks,'exact_block_marginals')
            k2=sum(v*v for _,_,v in cells)/n; Kvals.append(k2)
            for k in [2,3,4]:
                ktilde=sum(v**k for _,_,v in cells)
                if n<=5 and (k==2 or n<=4 and kind!=2):
                    check(lift(M,blocks,k)==ktilde,'direct_tensor_projector_trace')
                else:
                    check(ktilde<=sum(d**k for d in ranks),'higher_collision_rank_cap')
            for left,right in [(0,0),(0,1),(1,0),(2,1)]:
                fine_rows=setpart(n,0);fine_cols=setpart(n,0)
                check(Fblocks(M,fine_rows,fine_cols)<=Fblocks(M,setpart(n,left),setpart(n,right)),'independent_double_refinement')
            for D in sorted(set(ranks)):
                tail=2*sum(x*x for x in ranks if x>D)
                for cnt in [1,(n+1)//2,n,len(cells)]:
                    # Even the larger max(d_s,d_t) weight obeys the cut.
                    ww=sorted([max(ranks[t],ranks[s])*v for t,s,v in cells],reverse=True)[:cnt]
                    excess=max(F(0),sum(ww)-tail)
                    check(excess**2<=D**2*len(ww)*n*k2,'worst_adaptive_weighted_cell_mask')
            z=[sum(M[i][i] for i in s) for s in blocks]
            for idx,s in enumerate(blocks):
                check(z[idx]**2<=len(s)*S[idx][idx],'arbitrary_diagonal_block_trace_bound')
            signs=[(-1)**i for i in range(len(z))]
            check(abs(sum(a*b*sign for a,b,sign in zip(z,z[1:]+z[:1],signs)))<=sum(a*a for a in z),'signed_contraction_bound')
        for _ in range(27):
            coeff=[R.randint(-3,3) for _ in range(2*n+1)]
            check(sum(a*b*Kvals[(i-j)%n] for i,a in enumerate(coeff) for j,b in enumerate(coeff))>=0,'positive_spectral_toeplitz_forms')

for N in [20,30,36,45,72,84]:
    for d in range(2,N):
        if N%d:continue
        q=N//d; grp=[{i+j*q for j in range(d)} for i in range(q)]
        labels=[i//3 for i in range(N)]
        links={(labels[x],labels[y]) for g in grp for x in g for y in g}
        check(len(links)<=N*d and {x for g in grp for x in g}==set(range(N)),'interleaved_sharp_budget_control')
for deg in range(1,6):
    for trial in range(50):
        cs=[R.randint(-31,31) for _ in range(deg)]+[R.choice([-3,-1,1,5])]
        hlist=[R.randint(1,8) for _ in range(deg-1)]
        def pol(X): return sum(c*X**k for k,c in enumerate(cs))
        def linear(X):
            return sum((-1)**(len(hlist)-sum(bits))*pol(X+sum(b*h for b,h in zip(bits,hlist))) for bits in it.product([0,1],repeat=len(hlist)))
        import math
        expected=math.factorial(deg)*cs[-1]*math.prod(hlist)
        check(all(linear(x+1)-linear(x)==expected for x in [-5,0,9]),'uniform_polynomial_slope_after_differences')

w=lambda x:16*max(F(0),1-4*abs(x-F(3,2)))**2
check(sum(w(F(5*j,41)) for j in range(11,15))==F(35648,1681),'four_BGS_bare_revival_weights')
check(F(42,5)*F(8,3)==F(112,5) and F(112,5)>F(157511996,7245215)>F(8,3),'bare_diagonal_separate_from_bare_total')
args=argparse.ArgumentParser();args.add_argument('--json',action='store_true'); parsed=args.parse_args()
print(json.dumps({'status':'PASS','arithmetic':'exact integers and fractions','counts':dict(sorted(C.items())),'limits':'finite algebra and arithmetic only; no test proves the asymptotic or canonical BGS law'},sort_keys=True,indent=2) if parsed.json else 'PASS exact unmeasured adaptive bare-register finite controls')
