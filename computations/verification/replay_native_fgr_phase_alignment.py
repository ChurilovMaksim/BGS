#!/usr/bin/env python3
"""Exact finite native tensor-Weyl controls for phase-aligned FGR."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import lcm
from random import Random
import json

from replay_native_adaptive_cutoff import T, ZERO, act, add, mod, neg, need, root_reduce
from replay_native_fgr_graph import alias, check_orbits, sigma


def plus(V,W,q,k=0,a=1):
    for v,p in W.items():
        out=V.setdefault(v,Counter())
        for j,c in p.items():
            out[(j+k)%q]+=a*c
    return V


def scaled(V,a,q,k=0):
    return plus({},V,q,k,a)


def same(V,W,q,why):
    for v in set(V)|set(W):
        d=Counter(V.get(v,{}))
        d.subtract(W.get(v,{}))
        need(not root_reduce(d,q),why)


def nonzero(V,q):
    return any(root_reduce(p,q) for p in V.values())


def sq(V,q):
    out=Counter()
    for p in V.values():
        for j,a in p.items():
            for k,b in p.items():
                out[(j-k)%q]+=a*b
    return out


def inner(V,W,q):
    out=Counter()
    for v in set(V)&set(W):
        for j,a in V[v].items():
            for k,b in W[v].items():
                out[(k-j)%q]+=a*b
    return out


def weyl_matrix_covariance(N):
    inv8=pow(8,-1,N)
    E=lambda x,y:-inv8*(3*x*x-2*x*y+3*y*y)
    V=tuple(product((-N-1,-3,-1,0,1,3,N+2),repeat=2))
    hits=0
    for k,c in V:
        K,C=act(T,(k,c))
        need((K-k)%2==0 and (C-c)%2==0,"integer cat T preserves half-shift parity")
        for x,y in product(range(N),repeat=2):
            # In powers of e(1/(2N)), includes unnormalized M kernel on
            # both sides. Position exponents may use any integer lifts.
            left=2*E(x,y-c)+2*k*y-k*c
            right=2*E(x+C,y)+2*K*x+K*C
            need((left-right)%(2*N)==0,"exact position matrix M W_n = W_Tn M")
            hits+=1
    return hits


def one_step(v,N,inv=False):
    arr=[]; sign=1
    for n in v:
        a,s=alias(act((3,-2,-4,3) if inv else T,n),N)
        arr.append(a);sign*=s
    return tuple(arr),sign


def bare(V,N,q,inv=False):
    out={}
    for v,p in V.items():
        w,a=one_step(v,N,inv)
        plus(out,{w:p},q,a=a)
    return out


def charge(v,N):
    return tuple(sum(w[j] for w in v)%N for j in (0,1))


def random_zero_tensor(r,N,rng):
    v=[(rng.randrange(N),rng.randrange(N)) for _ in range(r-1)]
    v.append(mod(neg(charge(v,N)),N))
    need(charge(v,N)==ZERO,"constant equivariant tensor charge")
    return tuple(v)


def find_cycle(N,r,phase_order):
    rng=Random(519*N+37*r+phase_order)
    for it in range(500):
        v=random_zero_tensor(r,N,rng)
        w,a=one_step(v,N)
        path=[(v,1)]
        neg_count=int(a<0)
        while w!=v:
            path.append((w,a))
            w,b=one_step(w,N)
            a*=b
            neg_count+=int(b<0)
            need(len(path)<=2*N*N,"finite mod-N bare cycle bound")
        L=len(path)
        # Native half-shift aliases are a change of basis gauge; sign over
        # a whole cycle is one. Nontrivial intermediate signs still matter.
        need(a==1,"native ordinary-half gauge around full cycle")
        if L%phase_order==0 and (r==2 or neg_count):
            return path,neg_count
    raise ArithmeticError("could not find requested finite signed phase cycle")


def comm(n,F,N,q):
    out={}
    h=q//(2*N)
    for v,p in F.items():
        for j,vj in enumerate(v):
            m=sigma(n,vj)
            if m%N==0:
                continue
            wj,eps=alias(add(n,vj),N)
            w=v[:j]+(wj,)+v[j+1:]
            plus(out,{w:p},q,-h*m,eps)
            plus(out,{w:p},q,h*m,-eps)
    return out


def kick_mode(n,F,C,N,q):
    A=comm(n,F,N,q)
    a,b=C[n]
    # Actual coefficient is (a+ib)/4000; rescale all scores by 4000.
    return plus(scaled(A,a,q),A,q,q//4,b)


def swap_insert(F,i,j,N,q):
    # Left multiplication by N times the tensor transposition (i,j).
    out={}
    h=q//(2*N)
    for v,p in F.items():
        for w in product(range(N),repeat=2):
            v0,a=alias(add(w,v[i]),N)
            v1,b=alias(add(neg(w),v[j]),N)
            new=list(v)
            new[i],new[j]=v0,v1
            exponent=-h*(sigma(w,v[i])+sigma(neg(w),v[j]))
            plus(out,{tuple(new):p},q,exponent,a*b)
    return out


def position_swap_basis(N):
    # Independent position action: sum_v W_v ⊗ W_-v = N·Swap.
    count=0
    for a,b in product(range(N),repeat=2):
        out=defaultdict(Counter)
        for k,c in product(range(N),repeat=2):
            x,y=(a-c)%N,(b+c)%N
            j=(k*(2*a-c)-k*(2*b+c))%(2*N)
            out[x,y][j]+=1
        for w,Z in out.items():
            S=Counter({0:N}) if w==(b,a) else {}
            Z.subtract(S)
            need(not root_reduce(Z,2*N),"position matrix of Weyl swap insertion")
            count+=1
    return count


def read_pair_modes(C,groups):
    pairs=[]
    for n,G in groups:
        if len(G)>1:
            if -1 in G:
                n=G[-1]; G={0:n,1:G[0]}
            need(set(G)=={0,1} and act(T,n)==G[1],"forward T, not inverse, on the two paired support orbits")
            nn=G[1]
            a,b=C[n];c,d=C[nn]
            need(a*a+b*b==c*c+d*d==100 and (a+c,b+d)==(12,0),
                 "two native magnitudes 10 and phase-aligned pair sum 12")
            pairs.append((n,nn))
    need(len(pairs)==2,"exact complete Fourier support pair list")
    return pairs


def check_phase_case(N,r,d,C,pairs):
    orbit,nneg=find_cycle(N,r,d)
    q=lcm(4*N,d)
    k=q//d
    G={v:Counter({(-k*j)%q:a}) for j,(v,a) in enumerate(orbit)}
    need(nonzero(G,q),"nonzero exact base-phase vector")
    same(bare(G,N,q),scaled(G,1,q,k),q,"bare signed cycle has specified nonreal phase")
    same(bare(bare(G,N,q),N,q,inv=True),G,q,"ordinary signed bare inverse")
    swap_checks=0
    if N<=9:
        i,j=0,r-1
        P=swap_insert(G,i,j,N,q)
        same(bare(P,N,q),scaled(P,1,q,k),q,"tensor permutation insertion preserves exact cyclic phase")
        for n in (pairs[0][0],pairs[1][1]):
            same(comm(n,P,N,q),swap_insert(comm(n,G,N,q),i,j,N,q),q,
                 "collective commutator passes through inserted tensor permutation")
            swap_checks+=1
    wrong_phase=wrong_cat=0
    for n,np in pairs:
        Gn=kick_mode(n,G,C,N,q); Gp=kick_mode(np,G,C,N,q)
        U=bare(Gn,N,q)
        need(all(charge(v,N)==mod(n,N) for v in Gn),"native kick source Fourier charge")
        need(all(charge(v,N)==mod(np,N) for v in U),"forward T moves to the correct Fourier charge")
        S=comm(np,G,N,q)
        expect=scaled(S,12,q)
        direct=plus(scaled(Gp,1,q),U,q,-k)
        same(direct,expect,q,"phase-aligned score is exact native coefficient sum")
        if nonzero(S,q):
            need(nonzero(plus(plus(scaled(Gp,1,q),U,q,+k),expect,q,a=-1),q),
                 "wrong sign of the clock phase is genuinely detected")
            wrong_phase+=1
            if act((3,-2,-4,3),n)!=np:
                wrong_cat+=int(any(charge(v,N)!=mod(np,N) for v in bare(Gn,N,q,inv=True)))
        # Check the residual identity on an almost-aligned, non-eigenvector
        # finite model with a genuine zf-g difference, not just exact phases.
        G0=plus(scaled(G,1,q),{orbit[0][0]:Counter({0:1})},q,a=Q(1,13))
        F0=bare(G0,N,q,inv=True)
        zradius=Q(9,10)
        Dlt=plus(scaled(F0,zradius,q,k),G0,q,a=-1)
        eps=plus(bare(G0,N,q),G0,q,k,-1)
        rhs=plus(scaled(G0,zradius-1,q,k),bare(Dlt,N,q),q,a=-1)
        same(eps,rhs,q,"exact phase alignment residual Dg−ζg = (z−ζ)g−DΔ")
        E=kick_mode(n,G0,C,N,q)
        V=kick_mode(np,G0,C,N,q)
        p0=plus(scaled(V,1,q),bare(E,N,q),q,-k)
        a,b=C[n]
        r0=comm(np,eps,N,q)
        r1=plus(scaled(r0,a,q,-k),r0,q,q//4-k,b)
        expected=plus(scaled(comm(np,G0,N,q),12,q),r1,q)
        same(p0,expected,q,"phase-aligned pair has exactly one controlled score defect")

    scores={n:kick_mode(n,G,C,N,q) for n in C}
    H=Counter()
    for A in scores.values():
        H.update(sq(A,q))
    cov=Counter()
    for n,np in pairs:
        cov.update(inner(scores[np],bare(scores[n],N,q),q))
    deficit=Counter(H)
    for j,c in cov.items():
        deficit[(j-k)%q]+=c
        deficit[(k-j)%q]+=c
    Gram=Counter()
    paired={x for p in pairs for x in p}
    for n,A in scores.items():
        if n not in paired:
            Gram.update(sq(A,q))
    for n,np in pairs:
        Gram.update(sq(plus(scaled(scores[np],1,q),bare(scores[n],N,q),q,-k),q))
    diff=Counter(deficit);diff.subtract(Gram)
    need(not root_reduce(diff,q),"signed lag-one full score equals exact pair/singleton Gram")
    need(wrong_phase,"test activates at least one pair, detects incorrect ζ sign")
    return dict(N=N,tensor_slots=r,phase_order=d,signed_cycle_length=len(orbit),
                negative_gauge_steps=nneg,wrong_phase_witnesses=wrong_phase,
                inverse_cat_wrong_charge_witnesses=wrong_cat,permutation_insertion_checks=swap_checks)


def exact_neighbor_frame_sample():
    # N=3 exact sampled version of the native two-parameter neighbor frame.
    # alpha_x/(3/2) and beta_x/(sqrt(3)/2) are the integer vectors below.
    A=(1,0,-1); B=(-1,2,-1)
    out=[]
    for q in (3,5,7,9):
        def power(x,t,u):
            return (A[x]*t+B[x]*u)%q
        # Coefficients from conjugation by exp(i(t Re Z+u Im Z)) on the
        # matrix unit (x,x+1). The sign below is left factor minus right.
        diagonal_re=(2,-1,-1)
        diagonal_im=(0,1,-1)
        for x,t,u in product(range(3),range(q),range(q)):
            right=(x+1)%3
            # t contributes neighbor differences (6/(4*3) etc. after scaling).
            need((t*(diagonal_re[x]-diagonal_re[right])//3
                  +u*(diagonal_im[x]-diagonal_im[right])-power(x,t,u))%q==0,
                 "native N=3 forward conjugation difference")
        for x,y in product(range(3),repeat=2):
            c=Counter((power(y,t,u)-power(x,t,u))%q for t,u in product(range(q),repeat=2))
            if x==y:
                c.subtract({0:q*q})
            need(not root_reduce(c,q),"exact finite exponential frame inverse isolates neighbor")
        out.append(dict(root_order=q,frame_size=q*q,exact_gram_entries=9))
    return out


def rational_controls():
    delta=Q(1,10**4)
    h=Q(1,10**6)          # uniform bound on s*|beta|, not beta alone
    q=Q(20,21)
    weight=Q(11,10)
    Gs=8
    need(Q(117,100)*Q(31,10)*2<Gs,"normalized generator / s")
    need(Q(10,7)**2>2 and 1/(1-Q(5,56))<weight,"narrow native dual weight support")
    need(Gs*h<Q(1,2) and 1-delta-q*(1+2*Gs*h)>Q(1,22),
         "fixed uniform radius and stable Q resolvents")
    Rdiff=22**2*2*Gs
    mid=Gs*22*2 + 2*Rdiff+22*Gs
    rem_coeff=weight**2*(Q(Gs,3)+mid)
    vec_coeff=weight*(Gs+4*22*Gs)
    need(rem_coeff<20000 and vec_coeff<800,"relative cubic and vector Schur margins")

    paired=Q(18,25)
    need(12**2==Q(6,5)**2*10**2 and paired>Q(21,25)**2,
         "exact coefficient ratio on aligned 2-mode Gram each sign")
    need(Q(8)*Q(10,7)<12 and 12*h*h<Q(1,100),
         "two simultaneous phase defects cost below 12(s beta)^2 times the raw score")
    need((Q(21,25)-Q(1,100))**2/2>Q(1,3),"unit-circle directional FGR loss")
    need(Q(1,3)-delta/(2*(1-delta))>Q(1,4),"radial directional FGR loss")
    relative_error=2*20000*h+800**2*h**2
    need(relative_error<Q(1,4) and 9*h*h/8<delta,"full squared modulus and complementary radius")
    # Optional independent two-parameter triangular-frame raw-score bound.
    # Sum_{d≥1} d^-2≤2, two signed circular points at each distance.
    row_sum=Q(2*2,16)
    inverse_l1=1/(1-row_sum)
    need(row_sum==Q(1,4) and inverse_l1==Q(4,3),"inverse neighbor-frame bound")
    need(3*Q(22,7)*(2*inverse_l1*5)<128,"adjacent Givens plus Haar comparison constant")
    raw_coercivity=int((200*128)**2)
    return dict(S_times_beta_upper=str(h),candidate_radial_width=str(delta),
                relative_cubic_coefficient_divided_by_s=str(rem_coeff),
                relative_vector_coefficient_divided_by_s=str(vec_coeff),
                max_relative_squared_modulus_error=str(relative_error),
                aligned_pair_score_ratio="6/5",unit_phase_directional_loss="b_g^2/3",
                radial_directional_loss="b_g^2/4",raw_spectral_radius_bound="1-beta^2*kappa/8",
                literal_statement="N*s<=10^74 at t=10^-80",
                optional_raw_frame=dict(off_diagonal_row_sum_upper=str(row_sum),
                                        inverse_L1=str(inverse_l1),Haar_comparison="128 s N^4",
                                        kappa_denominator=f"{raw_coercivity} s^2 N^8"))


if __name__=="__main__":
    C,groups,orbits=check_orbits()
    pairs=read_pair_modes(C,groups)
    cases=((3,2,4),(3,3,4),(5,3,3),(5,4,3),(7,4,3),(9,3,4),(9,5,3),
           (15,4,3),(15,5,4),(21,6,3),(25,4,5),(27,5,3))
    print(json.dumps(dict(
        scope="Exact finite signed-tensor algebra plus rational margins, not an operator-limit formalization.",
        native_forward_pairs=[dict(source=n, target=p, coefficients=(C[n],C[p])) for n,p in pairs],
        direct_position_gauge=[dict(N=N,phase_equalities=weyl_matrix_covariance(N)) for N in (3,5,9,15,21,25)],
        full_exact_cyclic_phase_controls=[check_phase_case(N,r,d,C,pairs) for N,r,d in cases],
        position_basis_swap_insertions=[dict(N=N,rows=position_swap_basis(N)) for N in (3,5,9)],
        exact_sampled_neighbor_frame=exact_neighbor_frame_sample(),
        rational_relative_phase_aligned_margins=rational_controls(),
    ),indent=2,sort_keys=True))
