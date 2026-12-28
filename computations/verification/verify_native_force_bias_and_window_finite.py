"""Finite closed-gauge covariance, cyclic force windows and marked matching tests; no asymptotic simulation."""
if not __debug__:
    raise RuntimeError('Verification requires standard Python; -O/-OO/PYTHONOPTIMIZE is forbidden.')
from itertools import product, permutations
from collections import defaultdict
from fractions import Fraction
from math import gcd, factorial, prod
from random import Random
import json
from verify_native_cyclic_force_codes_finite import Z,I,roots,add,mul,bar,nrm,sm,mats,trace,eye,house,plus,neg,L,dft
cnt=defaultdict(int)
def check(b,cat):
    if not b:raise ArithmeticError('FAILED: '+cat+' at '+str(cnt[cat]))
    cnt[cat]+=1

def dot(x,y,n=3):return sum(i*j for i,j in zip(x,y))%n

def actual_covariances(m):
    # True rational-Eisenstein unitary, denominator scalings omitted only when cancelling identically.
    G=list(product(range(3),repeat=m));g=len(G);zero=G[0];U,d=house((1,2,-2));H,e=house((2,0,-1));D=[[roots[(2*i*i+i)%3] if i==j else Z for j in range(3)] for i in range(3)];U=mats(U,mats(D,H));
    U=[[mul(U[i][j],roots[(i+j*j)%3]) for j in range(3)] for i in range(3)]
    def true_mark(s):
        y=eye(3)
        for si in s:y=mats(y,[[mul(roots[(si*i)%3],U[i][j]) for j in range(3)] for i in range(3)])
        return nrm(trace(y))
    raw={s:true_mark(s) for s in G};a={v:raw[neg(L(v))] for v in G};kernel=[h for h in G if L(h)==zero]
    # Invert exact intensity field to obtain full B, with common denominator g.
    un=dft({v:(z,0) for v,z in a.items()},G,m);B={r:un[neg(r)] for r in G}
    positive=dft({r:(nrm(B[r]),0) for r in G},G,m); signed=dft({r:mul(B[r],B[r]) for r in G},G,m)
    for u in G:
        direct=sum(a[v]*a[plus(v,u)] for v in G);ref=sum(a[v]*a[plus(u,neg(v))] for v in G)
        check(positive[u]==(g*direct,0) and signed[u]==(g*ref,0),'actual_two_distinct_covariances_all_gauges')
        if m<=4 and u[0]==0:
            z=neg(L(u));common=sm(mul(roots[dot(h,s)],(raw[s]*raw[plus(s,z)],0)) for h in kernel for s in G)
            anti=sm(mul(roots[dot(h,s)],(raw[s]*raw[plus(neg(s),z)],0)) for h in kernel for s in G)
            check(common==(direct,0) and anti==(ref,0),'all_true_common_mark_annihilator_terms')
    if len(kernel)>1:
        check(any(sum(raw[s]*raw[plus(s,neg(L(u)))] for s in G)!=sum(a[v]*a[plus(v,u)] for v in G) for u in G),'reject_unrestricted_common_mark_replacement')
    check(any(positive[u]!=signed[u] for u in G),'reject_missing_mark_reversal')

def phase_gram():
    rng=Random(56554)
    # Literal particle-basis contractions: trial phase factors and fixed point constraints,
    # independently of the cycle-trace formula used to bound the analytic Gram entries.
    for R in range(2,7):
        ps=list(permutations(range(R)));X=list(product(range(3),repeat=R))
        for t in range(100):
            probes=[rng.randrange(3) for _ in range(R)];slopes=[1,-1,1]
            # Equal slopes 0/2 do receive unequal intercepts; across slopes coincidence is fine.
            q=[(0,0,2)[b] for b in probes];a=[slopes[b] for b in probes]
            group=[pi for pi in ps if all(a[i]==a[pi[i]] for i in range(R))]
            pi=rng.choice(group);si=pi if t%2 else rng.choice(group)
            tot=Z
            for x in X:
                if any(x[pi[i]]!=x[si[i]] for i in range(R)):continue
                f=sum(q[i]*(x[pi[i]]-x[i]) for i in range(R))%3
                tot=add(tot,roots[f])
            if pi==si:
                good=all(probes[i]==probes[pi[i]] for i in range(R));check(tot==(3**R if good else 0,0),'actual_intercept_dephases_cross_probe_matching')
            else:check(nrm(tot)<=3**(2*R-2),'offdiagonal_intercept_seam_order')
    for n in (3,9,27):
        for e in range(n):
            # Exact trace of Ad Z^e on off-diagonal matrix units plus the n-1 dimensional traceless diagonal.
            hist=[0]*n;hist[0]=n-1
            for i,j in product(range(n),repeat=2):
                if i!=j:hist[e*(i-j)%n]+=1
            w=n//3
            for j in reversed(range(2*w,n)):h=hist[j];hist[j]=0;hist[j-w]-=h;hist[j-2*w]-=h
            check(hist==[n*n-1 if e==0 else -1]+[0]*(n-1),'traceless_swap_overlap_exact_nonprimitive_marks')

def masks():
    for m in range(3,14):
        for b in product((0,1),repeat=m):
            chosen=set()
            for i,v in enumerate(b):
                if v and not {i,(i-1)%m,(i+1)%m}&chosen:chosen.add(i)
            check(3*len(chosen)>=sum(b) and all((i+1)%m not in chosen for i in chosen),'cyclic_two_step_disjoint_packing')
    rng=Random(77123)
    for n in (3,5,9,15):
        for q in range(1,5):
            for t in range(30):
                sizes=[rng.randrange(3,11) for _ in range(q)];seps=[rng.randrange(3) for _ in range(q)];m=sum(sizes)+sum(seps);j=rng.randrange(m);blocks=[]
                for g,s in zip(seps,sizes):j+=g;blocks.append([(j+a)%m for a in range(s)]);j+=s
                for _ in range(50):
                    y=[rng.randrange(n) for _ in range(q)];u=[0]*m
                    for x,ii in zip(y,blocks):
                        for pos in ii:u[pos]=x
                    z=L(u,n);check(sum(x!=0 for x in z)>=sum(s-2 for x,s in zip(y,sizes) if x),'true_contiguous_force_window_hamming_lower')
    check(L((2,)*8,8)==(0,)*8,'reject_even_modulus_window_claim')

def aligned():
    v=Fraction(4,5);rng=Random(32854)
    for n in (3,5,9):
        for p in range(1,6 if n==3 else 5):
            G=list(product(range(n),repeat=p));K=sum(not any(L(x,n)) for x in G)
            for k in (1,2,3,5,11):
                hists=[sum(z!=0 for z in L(x,n)) for x in G];av=sum(v**(h*k) for h in hists if h)/len(G)
                check(av<=min(v**k,K*((Fraction(1,n)+(1-Fraction(1,n))*v**k)**p-Fraction(1,n)**p)),'exact_attainable_dual_weight_enumerator')
                for a in (G if len(G)<500 else rng.sample(G,200)):
                    ck=sum(z!=0 for z in L(a*k,n));check(ck==k*sum(z!=0 for z in L(a,n)),'true_repeated_hamming_factor')
                for _ in range(8):
                    r=tuple(rng.randrange(n) for _ in range(p*k));u=rng.choice(G)
                    sig=lambda x:tuple(sum(x[i*p+j] for i in range(k))%n for j in range(p))
                    check(sig(L(r,n))==L(sig(r),n) and dot(r,u*k,n)==dot(sig(r),u,n),'sum_force_image_and_dual_bijection')
    for m in range(2,301):
        for k in range(2,24):
            desired=[d for d in range(2,k+1) if m%d==0];shifts={j for d in desired for j in range(0,m,m//d)}-{0};dval=sum(sum(gcd(z,d)==1 for z in range(1,d+1)) for d in desired)
            check(len(shifts)==dval,'positive_primitive_union_totient_count')

if __name__=='__main__':
    for m in (3,4,5):actual_covariances(m)
    phase_gram();masks();aligned();print(json.dumps({'status':'PASS','checks':dict(sorted(cnt.items())),'scope':'exact finite tests/synthetic unitaries, not a native asymptotic proof'},sort_keys=True))
