#!/usr/bin/env python3
"""Exact finite nonnegative prefix/Kraft pressure toy and bare recurrence checks."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb
import json


N = 7
D = 64
MEMORY = 5
PHASE = 3
CAP = 7
GOOD = (-1,0,1)
BAD = (-3,-2,2,3)
CODES = (
    ("0","10","110","111"),
    ("00","010","011","10"),
    ("0","101","110","111"),
)
STATES = tuple(product(range(N),range(N),range(MEMORY)))
STATE_INDEX = {s:i for i,s in enumerate(STATES)}


def need(v,what):
    if not v:
        raise ArithmeticError(what)


def shift(a,b,r,n):
    return b,(6*b-a+r)%n


def codebook(a,b,h,t):
    # Depends on the prefix digest h, as well as time and current pair.
    words = CODES[(t+h+a-b)%len(CODES)]
    perm = (3*h+t+b)%len(words)
    words = words[perm:]+words[:perm]
    return tuple(reversed(words)) if (h+a)%2 else words


def good_num(a,b,r):
    if (a,b)==(0,0):
        return 4 if r==0 else 48
    return 1+(3*a+2*b+r)%4


def bad_raw_num(a,b,r):
    return 8*(3+(a*a-b+r)%6)


def change(a,b,h,t,r):
    u,v=shift(a,b,r,N)
    return u,v,(3*h+2*r+a+3*b+t)%MEMORY


def transition_table():
    T=[]
    max_bad=-1
    max_unweighted_bad=-1
    max_witness=None
    for t in range(PHASE):
        ff=[]
        for a,b,h in STATES:
            C=codebook(a,b,h,t)
            need(len(C)==len(set(C))==len(BAD)
                 and not any(y.startswith(x) for x,y in product(C,repeat=2) if x!=y),
                 "conditioned codebook is prefix-free")
            kraft=sum((Q(1,2**len(s)) for s in C),Q(0))
            need(kraft<=1,"conditioned Kraft inequality")
            G=tuple((STATE_INDEX[change(a,b,h,t,r)],good_num(a,b,r)) for r in GOOD)
            B=[]
            unweighted=0
            for r,c in zip(BAD,C):
                q=bad_raw_num(a,b,r)
                w=2**len(c)
                need(q%w==0,"integerized dyadic weights")
                B.append((STATE_INDEX[change(a,b,h,t,r)],q//w))
                unweighted+=q
            weighted=sum(q for _,q in B)
            need(weighted<=D,"exact weighted bad row cost at most Kraft normalization")
            if weighted>max_bad:
                max_bad=weighted
                max_witness=dict(state=[a,b,h],time_class=t,code=C,weighted_numerator=weighted,
                                 unweighted_numerator=unweighted,kraft=str(kraft))
            max_unweighted_bad=max(max_unweighted_bad,unweighted)
            ff.append((G,tuple(B)))
        T.append(ff)
    need(max_unweighted_bad>D and max_bad<D,"unweighted alternatives and normalized true row costs differ")
    return T,Q(max_bad,D),Q(max_unweighted_bad,D),max_witness


def good_run_controls():
    # The good run's weight ignores the history digest and phase, hence
    # these base-state row sums also hold for every conditioned prefix.
    G={(a,b):tuple((shift(a,b,r,N),good_num(a,b,r)) for r in GOOD)
       for a,b in product(range(N),repeat=2)}
    C=Q(25,12)
    rho=Q(3,4)
    V={x:1 for x in G}
    max_rows=[]
    for l in range(13):
        M=Q(max(V.values()),D**l)
        need(M<=C*rho**l,"prefix-uniform contiguous-good run bound")
        if l==1:
            need(M==Q(25,16) and M>1,"no useful one-step good row contraction")
        if l==2:
            need(M<rho**2,"strict unit-length-two block contraction")
        max_rows.append(dict(length=l,exact_maximum_good_row_sum=str(M),
                             proposed_row_upper=str(C*rho**l)))
        V={x:sum(w*V[y] for y,w in G[x]) for x in G}
    return C,rho,max_rows


def prefix_witness():
    hist={ (0,0):[(0,())] }
    # Values are actual finite words; find two genuine prefixes at the same
    # time with the same base pair and distinct conditioned bad allocations.
    for t in range(3):
        F={}
        for (a,b),paths in hist.items():
            for h,prefix in paths:
                for r in GOOD+BAD:
                    u,v,w=change(a,b,h,t%PHASE,r)
                    F.setdefault((u,v),[]).append((w,prefix+(r,)))
        hist=F
    for (a,b),paths in hist.items():
        for h,x in paths:
            for g,y in paths:
                X,Y=codebook(a,b,h,0),codebook(a,b,g,0)
                if tuple(map(len,X))!=tuple(map(len,Y)):
                    return dict(common_pair=[a,b],prefix_one=x,prefix_two=y,
                                digests=[h,g],conditioned_code_one=X,conditioned_code_two=Y)
    raise ArithmeticError("toy must genuinely use the causal history in its bad weights")


def row_for_pattern(T,start,pattern):
    V=[1]*len(STATES)
    for i in reversed(range(len(pattern))):
        phase=T[(start+i)%PHASE]
        V=[sum(a*V[j] for j,a in choices[pattern[i]]) for choices in phase]
    return V


def rows_for_bad_count(T,start,m):
    V=[[1]+[0]*m for _ in STATES]
    for i in reversed(range(m)):
        K=[]
        for G,B in T[(start+i)%PHASE]:
            v=[sum(a*V[j][q] for j,a in G) for q in range(m+1)]
            for q in range(1,m+1):
                v[q]+=sum(a*V[j][q-1] for j,a in B)
            K.append(v)
        V=K
    return V


def brute_tree(T,start,s,m):
    counts=[0]*(m+1)
    def rec(i,s,q,w):
        if i==m:
            counts[q]+=w
            return
        for tag,children in enumerate(T[(start+i)%PHASE][s]):
            for d,c in children:
                rec(i+1,d,q+tag,w*c)
    rec(0,s,0,1)
    return counts


def good_runs(pattern):
    v=0
    run=False
    for x in pattern:
        if x==0 and not run:
            v+=1
        run=(x==0)
    return v


def pressure_controls(T,C,rho,A):
    trials=[]
    fixed_tests=coefficient_tests=pressure_tests=tail_tests=0
    mark_weights=(Q(0),Q(1,100),Q(1,20),Q(1,8),Q(1,2),Q(1))
    # Rationally compare the entropy-corrected pressure at bad density 1/100.
    z=Q(1,20)
    need((rho+C*A*z)**100 < z,"strict finite rational pressure budget")
    for m in range(1,CAP+1):
        mdata=dict(length=m)
        max_selected={}
        max_pressure={str(w):Q(0) for w in mark_weights}
        for start in range(PHASE):
            pathrows=[[0]*(m+1) for _ in STATES]
            for flags in product((0,1),repeat=m):
                V=row_for_pattern(T,start,flags)
                q=sum(flags)
                R=good_runs(flags)
                U=C**R*rho**(m-q)*A**q
                need(Q(max(V),D**m)<=U<=C**(q+1)*rho**(m-q)*A**q,
                     "exact fixed-mask bound, counting only nonempty good runs")
                fixed_tests+=len(STATES)
                for k,v in enumerate(V):
                    pathrows[k][q]+=v
                if m==CAP:
                    old=max_selected.get(q,Q(0))
                    max_selected[q]=max(old,Q(max(V),D**m))
            alternate=rows_for_bad_count(T,start,m)
            need(pathrows==alternate,"two independent exact methods agree per prefix and bad count")
            if m in (5,6):
                for key in ((0,0,0),(2,5,4)):
                    k=STATE_INDEX[key]
                    need(pathrows[k]==brute_tree(T,start,k,m),
                         "dynamic pressure coefficients equal explicit full tree expansion")
            for row in pathrows:
                for q,v in enumerate(row):
                    need(Q(v,D**m)<=comb(m,q)*C**(q+1)*rho**(m-q)*A**q,
                         "exact positive bad-count coefficient bound")
                    coefficient_tests+=1
                for beta in mark_weights:
                    value=sum((Q(v,D**m)*beta**q for q,v in enumerate(row)),Q(0))
                    need(value<=C*(rho+beta*C*A)**m,"weighted pressure bound")
                    max_pressure[str(beta)]=max(max_pressure[str(beta)],value)
                    pressure_tests+=1
                    if 0<beta<1:
                        for k in (0,m//3):
                            mass=sum(row[:k+1])
                            need(Q(mass,D**m)<=beta**(-k)*C*(rho+beta*C*A)**m,
                                 "finite low-bad-count generating bound")
                            tail_tests+=1
        mdata.update(pressure_maxima={q:str(x) for q,x in max_pressure.items()},
                     pressure_envelopes={str(beta):str(C*(rho+beta*C*A)**m)
                                         for beta in mark_weights})
        if max_selected:
            mdata["largest_per_placement_row_by_bad_count"]={q:str(x) for q,x in max_selected.items()}
        trials.append(mdata)
    return dict(fixed_bad_placement_prefix_checks=fixed_tests,bad_count_coefficient_checks=coefficient_tests,
                weighted_pressure_checks=pressure_tests,tail_coefficient_sum_checks=tail_tests,
                entropy_corrected_beta=str(z),entropy_density_denominator=100,fixtures=trials)


def cyclic_force(word,n):
    m=len(word)
    return tuple((word[(i-1)%m]-6*word[i]+word[(i+1)%m])%n for i in range(m))


def modular_fibers(n,m):
    truth=Counter()
    for word in product(range(n),repeat=m):
        truth[cyclic_force(word,n)]+=1
    need(sum(truth.values())==n**m and max(truth.values())<=n*n,
         "full enumeration of drive fibers has at most N squared per drive")
    candidates=sorted(truth) if n**m<=3000 else [min(truth),max(truth),max(truth,key=truth.get),
                                               (0,)*m,tuple((i*i+2)%n for i in range(m))]
    for b in candidates:
        out=0
        for x,y in product(range(n),repeat=2):
            d=[x,y]
            for j in range(1,m-1):
                d.append((6*d[-1]-d[-2]+b[j])%n)
            if cyclic_force(d,n)==b:
                out+=1
        need(out==truth[b],"same drive counts from deterministic two-coordinate recurrence")
    return dict(N=n,cyclic_length=m,raw_words=n**m,attained_drives=len(truth),
                largest_fiber=max(truth.values()),two_coordinate_fiber_crosschecks=len(candidates))


def bare_weyl_path():
    # Zero kick: p harmonic initially 0, q harmonic k initially 1.
    # This nonconstant Weyl vector follows an exact deterministic itinerary.
    k,c=1,0
    orbit=[(k,c)]
    for _ in range(8):
        k,c=3*k+2*c,4*k+3*c
        orbit.append((k,c))
    need(orbit[:5]==[(1,0),(3,4),(17,24),(99,140),(577,816)],
         "literal unperturbed Weyl path")
    coords=[p for _,p in orbit]
    need(all(coords[j-1]-6*coords[j]+coords[j+1]==0 for j in range(1,len(coords)-1)),
         "deterministic bare unwrapped offset recurrence")
    mod=[]
    for n in (5,9,13,21):
        u=(1,0)
        c0=u
        graph=[]
        while not graph or u!=c0:
            graph.append(u)
            u=((3*u[0]+2*u[1])%n,(4*u[0]+3*u[1])%n)
            need(len(graph)<=n*n,"invertible Weyl-label map has a finite orbit")
        z=tuple(p for _,p in graph)
        need(len(set(z))>1 and cyclic_force(z,n)==(0,)*len(z),"nonconstant bare winding orbit")
        mod.append(dict(N=n,offset_path=z,period=len(graph)))
    return dict(initial_q_harmonic=1,initial_p_harmonic=0,integer_path=orbit,modular_path_examples=mod)


def winding_witness_arithmetic():
    # r=(1−cos(7θ))(1+cos θ) and r(q+1/2) contributes (-1)^k.
    # The p-frequency +1 of cos(2πp−α) is conjugate((-3+4i)/5)/2.
    r=Counter()
    for a,b in product({0:2,7:-1,-7:-1}.items(),{0:2,1:1,-1:1}.items()):
        r[a[0]+b[0]]+=a[1]*b[1]
    witnesses=[]
    for k in (0,1):
        a,b=[Q((-1)**k*r[k]*j,4000) for j in (-3,-4)]
        modulus=Q(r[k],800)
        need(a*a+b*b==modulus*modulus,"exact native Fourier coefficient modulus")
        need(4*k-3!=0,"witness lies off the (3,4)-carrier and off the q axis")
        witnesses.append(dict(frequency=(k,1),real=str(a),imaginary=str(b),
                              coefficient_modulus=str(modulus)))
    need(0*1-1*1==-1 and witnesses[0]["coefficient_modulus"]=="1/200"
         and witnesses[1]["coefficient_modulus"]=="1/400",
         "two independent mixed native frequencies")
    count=0
    H=40
    for c,cp in product(range(-H,H+1),repeat=2):
        if (cp-3*c)%4:
            continue
        k=(cp-3*c)//4
        kp=3*k+2*c
        need(cp==4*k+3*c and kp==Q(3*cp-c,4) and abs(kp)<=H,
             "integer bare winding relations")
        if kp or cp:
            need(max(abs(kp),abs(kp-cp))>=1,"at least one nonzero integer first-order test")
            count+=1
    return dict(native_mixed_witnesses=witnesses,witness_determinant=-1,
                exact_nonconstant_winding_controls=count,finite_offset_cap=H,
                claim="Arithmetic only: neither a derivative remainder nor an actual no-isometry statement is certified here.")


def main():
    T,A,A0,witness=transition_table()
    C,rho,good=good_run_controls()
    print(json.dumps(dict(
        toy_dimension=dict(modulus=N,pair_states=N*N,history_digest_states=MEMORY,time_classes=PHASE),
        codebooks=CODES,prefix_dependence_witness=prefix_witness(),
        good_run_C=str(C),good_run_rho=str(rho),good_run_row_checks=good,
        exact_A_weighted_bad_row_maximum=str(A),unweighted_bad_row_maximum=str(A0),
        weighted_bad_row_witness=witness,
        toy_pressure=pressure_controls(T,C,rho,A),
        modular_force_fibers=[modular_fibers(n,m) for n,m in ((5,4),(7,4),(9,5),(15,4),(21,3))],
        intentional_bare_no_isometry_caveat=bare_weyl_path(),
        winding_witness_arithmetic=winding_witness_arithmetic(),
        scope="Exact deterministic finite toy and bare checks only; no estimate of the actual nonzero-kick native operator gap."
    ),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
