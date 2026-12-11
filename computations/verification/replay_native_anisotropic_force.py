#!/usr/bin/env python3
"""Exact finite Fourier, cone, and full-word matrix-path arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import factorial, prod
import json


def need(v,what):
    if not v:
        raise ArithmeticError(what)


def sign(x):
    return int(x>0)-int(x<0)


def qpair(a,b=0):
    return Q(a),Q(b)


def add(x,y):
    return x[0]+y[0],x[1]+y[1]


def neg(x):
    return -x[0],-x[1]


def sub(x,y):
    return add(x,neg(y))


def scale(x,a):
    return x[0]*a,x[1]*a


def mul(x,y):
    return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def sign2(x):
    a,b=x
    sa,sb=sign(a),sign(b)
    if not sa:
        return sb
    if not sb or sa==sb:
        return sa
    return sa*sign(a*a-2*b*b)


def abs2(x):
    return x if sign2(x)>=0 else neg(x)


def le(x,y):
    return sign2(sub(x,y))<=0


def max2(x,y):
    return y if le(x,y) else x


def min2(x,y):
    return x if le(x,y) else y


def balanced(k,c):
    return qpair(k,Q(c,2)),qpair(k,Q(-c,2))


def cat(k,c):
    return 3*k+2*c,4*k+3*c


def four_r():
    r=Counter()
    for (a,x),(b,y) in product({0:2,7:-1,-7:-1}.items(),{0:2,1:1,-1:1}.items()):
        r[a+b]+=x*y
    return r


def native_modes():
    rr=four_r()
    out=[]
    for k in range(-9,10):
        a=2000*int(abs(k)==7)+100*rr[k]-400*int(k==0)
        b=5*(rr[k+1]-rr[k-1])
        if a or b:
            out.append((k,0,a,b,abs(a)+abs(b)))
        if rr[k]:
            for l in (-1,1):
                s=rr[k]*(-1 if k%2 else 1)
                a,b=-3*s,-4*l*s
                w=5*abs(s)
                need(a*a+b*b==w*w,"exact mixed Fourier weight")
                out.append((k,l,a,b,w))
    need(len(out)==32,"native finite Fourier support count")
    return out


def atan_boxes(d,j=9):
    a=sum((Q((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(j)),Q(0))
    b=a+Q((-1)**j,(2*j+1)*d**(2*j+1))
    return min(a,b),max(a,b)


def exp_upper(x,d):
    head=sum((x**j/factorial(j) for j in range(d+1)),Q(0))
    ratio=x/(d+2)
    need(0<=ratio<1,"geometric exponential tail")
    return head+x**(d+1)/factorial(d+1)/(1-ratio)


def constants(modes):
    a,b=atan_boxes(5)
    c,d=atan_boxes(239)
    pi_lo,pi_hi=16*a-4*d,16*b-4*c
    need(3<pi_lo<pi_hi<Q(22,7),"exact rational pi enclosure via Machin identity")
    W_int=sum(w*(abs(k)+abs(l)) for k,l,_,_,w in modes)
    W_upper=Q(44,7)*Q(W_int,4000)
    need(W_int==29660 and W_upper==Q(16313,350)<50,
         "finite native weighted Wiener bound")
    e_up=exp_upper(Q(18,16),8)
    need(e_up<Q(31,10),"rational exponential enclosure")
    # x=9W exp(18/16)|t| is the geometric growth parameter of a
    # rising Lie-series majorant; it is safely below one half.
    time=Q(1,10**6)
    x=9*W_upper*e_up*time
    rise=2*W_upper*e_up*7*time
    coarse=2*50*Q(31,10)*7*time
    need(x<Q(1,2) and rise<coarse<Q(3,1000),"strict rational small-time boxes")
    need(-Q(1,20)+rise<-Q(1,25)
         and -Q(1,20)+Q(3,1000)<-Q(1,25),"bare damping after a rising bound")
    return dict(native_mode_table=[
                    dict(k=k,l=l,re_4000g=a,im_4000g=b,integer_modulus_majorant=w)
                    for k,l,a,b,w in modes],
                weighted_integer_score=W_int,W_upper=str(W_upper),
                rational_exp_9_over_8_upper=str(e_up),coarse_exp_9_over_8_upper="31/10",
                time_upper=str(time),lifted_rising_series_parameter_upper=str(x),
                rise_upper=str(rise),coarse_rise_upper=str(coarse),
                damped_exponent_upper=str(-Q(1,20)+rise),required_damped_exponent_upper="-1/25")


def geometry(modes):
    lam=qpair(3,2)
    inv=qpair(3,-2)
    need(mul(lam,inv)==qpair(1) and sign2(inv)>0 and sign2(sub(inv,qpair(Q(1,5))))<0,
         "positive Pell inverse below one fifth")
    need(sign2(sub(lam,qpair(1)))>0,"expanding eigenvalue")
    need(le(sub(qpair(1),inv),sub(lam,qpair(1))),"bare cone coefficient ordering")
    nchecks=0
    qchecks=0
    shifts=0
    for k,c in product(range(-25,26),repeat=2):
        u,s=balanced(k,c)
        p,q=cat(k,c)
        U,S=balanced(p,q)
        need(U==mul(lam,u) and S==mul(inv,s),"exact eigen-coordinates")
        k2=qpair(abs(k)); c2=qpair(0,Q(abs(c),2))
        norm=max(abs(k),abs(c))
        norm_out=max(abs(p),abs(q))
        addabs=add(abs2(s),abs2(u))
        difabs=abs2(sub(abs2(s),abs2(u)))
        need(addabs==scale(max2(k2,c2),2)
             and difabs==scale(min2(k2,c2),2),"both exact balanced absolute-value identities")
        need(le(qpair(norm),addabs) and norm_out<=7*norm,
             "input norm lower and cat sup norm upper")
        need(le(difabs,qpair(0,abs(c))),"endpoint bounded-offset balance")
        log_ratio=scale(sub(sub(abs2(S),abs2(U)),sub(abs2(s),abs2(u))),Q(1,16))
        need(le(log_ratio,qpair(-Q(norm,20))),"bare anisotropic decay")
        if norm:
            need(sign2(sub(log_ratio,qpair(-Q(norm,20))))<0,"nonzero bare strict decay")
        nchecks+=1
        for a,b,_,_,_ in modes:
            need(abs(a*c-b*k)<=(abs(a)+abs(b))*norm,
                 "one Lie insertion determinant dominated by input size")
            na,sa=balanced(a,b)
            wexp=scale(sub(sub(abs2(add(s,sa)),abs2(add(u,na))),sub(abs2(s),abs2(u))),Q(1,16))
            need(le(wexp,scale(add(abs2(sa),abs2(na)),Q(1,16)))
                 and le(wexp,qpair(Q(18,16))),"weighted frequency shift price")
            qchecks+=1
    for a,b,_,_,_ in modes:
        u,s=balanced(a,b)
        need(max(abs(a),abs(b))<=9
             and add(abs2(s),abs2(u))==scale(max2(qpair(abs(a)),qpair(0,Q(abs(b),2))),2)
             and le(add(abs2(s),abs2(u)),qpair(18)),
             "native support radius and exact sum of balanced shifts")
        shifts+=1
    need(max(abs(i) for k,l,_,_,_ in modes for i in (k,l))==9,"support radius attained")
    need(max(map(abs,cat(1,1)))==7,"cat sup norm attained")
    return dict(lattice_cone_checks=nchecks,lie_determinant_and_weight_checks=qchecks,
                native_shift_radius_checks=shifts,lambda_qsqrt2=(3,2),inverse_lambda_qsqrt2=(3,-2),
                support_radius=9,anisotropic_shift_price_exponent="18/16")


LABELS=((-2,-1),(1,-1),(-1,0),(1,0),(-1,1),(3,1))
FIBERS=(-1,0,1)
D=128


def toy_matrix():
    # M/D is the signed *weighted* Fourier matrix. Defining the unweighted
    # matrix by diagonal similarity lets every finite operation remain rational.
    n=len(LABELS)
    M=[[ (7*i+5*j+2*i*j+3)%11-5 for j in range(n)] for i in range(n)]
    w=[Q(2) if k*c<0 else Q(1,2) if k*c>0 else Q(1) for k,c in LABELS]
    A=[[abs(x) for x in row] for row in M]
    col=[Q(sum(A[i][j] for i in range(n)),D) for j in range(n)]
    rho=Q(3,4)
    envelopes=[rho**max(abs(k),abs(c)) for k,c in LABELS]
    need(all(f<=g<=rho for f,g in zip(col,envelopes))
         and any(x<0 for row in M for x in row),"nonnegative weighted majorant and smoothing columns")
    return M,A,w,col,envelopes,rho


def zeros(n):
    return [[0]*n for _ in range(n)]


def matrix_product(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]


def identity(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]


def restricted_step(A,c0,c1):
    return [[A[i][j] if LABELS[i][1]==c1 and LABELS[j][1]==c0 else 0
             for j in range(len(LABELS))] for i in range(len(LABELS))]


def ordered_product(A,word):
    P=identity(len(LABELS))
    for c0,c1 in zip(word,word[1:]):
        P=matrix_product(restricted_step(A,c0,c1),P)
    return P


def add_matrix(A,B):
    for i,row in enumerate(B):
        for j,w in enumerate(row):
            A[i][j]+=w


def clean(word,B,cycle=False):
    if B is None:
        return True
    if cycle:
        v=word[:-1]
        return all(abs(v[i-1]-6*v[i]+v[(i+1)%len(v)])<=B for i in range(len(v)))
    return all(abs(a-6*b+c)<=B for a,b,c in zip(word,word[1:],word[2:]))


def path_controls():
    M,A,w,columns,envelopes,rho=toy_matrix()
    n=len(LABELS)
    limits=[]
    paths=0
    record_matrices=0
    weight_ratio=max(w)/min(w)
    matrix_power=identity(n)
    for m in range(1,7):
        den=D**m
        matrix_power=matrix_product(A,matrix_power)
        bins={}
        for ps in product(range(n),repeat=m+1):
            word=tuple(LABELS[j][1] for j in ps)
            exact=prod(M[b][a] for a,b in zip(ps,ps[1:]))
            if word not in bins:
                bins[word]=zeros(n),zeros(n)
            R,S=bins[word]
            R[ps[-1]][ps[0]]+=exact
            S[ps[-1]][ps[0]]+=abs(exact)
            paths+=1
        tot_majorant=zeros(n)
        for word,(R,S) in bins.items():
            need(R==ordered_product(M,word) and S==ordered_product(A,word),
                 "fourier path bins exactly match masked matrix products")
            for i,j in product(range(n),repeat=2):
                need(abs(R[i][j])<=S[i][j],"entrywise path majorant after summing coherently in the word")
            add_matrix(tot_majorant,S)
            record_matrices+=1
        need(tot_majorant==matrix_power,"all words partition Fourier paths exactly")
        global_weighted=Q(sum(map(sum,tot_majorant)),den)
        expected=sum(envelopes,Q(0))*rho**(m-1)
        need(global_weighted<=expected,"apply summable weighted column envelope to a common input first")
        for j in range(n):
            need(Q(sum(tot_majorant[i][j] for i in range(n)),den)<=envelopes[j]*rho**(m-1),
                 "fixed initial Fourier index, all words summed before a supremum")
        variants=[]
        for B in (None,4,5):
            allowed=0
            cyclic_count=0
            cycle_coherent=cycle_bound=0
            sum_weighted=sum_positive=0
            sum_unweighted=Q(0)
            for word,(R,S) in bins.items():
                if clean(word,B):
                    val=sum(sum(map(abs,row)) for row in R)
                    maj=sum(map(sum,S))
                    un=sum((Q(abs(R[i][j]))*w[j]/w[i] for i,j in product(range(n),repeat=2)),Q(0))
                    hs2=sum((Q(R[i][j])*w[j]/w[i])**2 for i,j in product(range(n),repeat=2))
                    need(hs2<=un**2 and un<=weight_ratio*val,
                         "entry-l1 unweighting dominates the Hilbert-Schmidt norm of each word")
                    need(val<=maj,"weighted coherent bin bound")
                    allowed+=1
                    sum_weighted+=val
                    sum_positive+=maj
                    sum_unweighted+=un
                if word[0]==word[-1] and clean(word,B,True):
                    val=abs(sum(R[i][i] for i in range(n)))
                    maj=sum(S[i][i] for i in range(n))
                    need(val<=maj,"cyclic diagonal telescopes the endpoint weights")
                    cycle_coherent+=val
                    cycle_bound+=maj
                    cyclic_count+=1
            need(Q(sum_weighted,den)<=Q(sum_positive,den)<=global_weighted<=expected
                 and sum_unweighted/den<=weight_ratio*Q(sum_positive,den),
                 "one absolute norm-sum enclosure for every selected complete word family")
            need(cycle_coherent<=cycle_bound<=sum(tot_majorant[i][i] for i in range(n)),
                 "whole coherent cyclic sum bounded by Fourier matrix path diagonals")
            variants.append(dict(force_bound=B,accepted_open_words=allowed,
                                 open_weighted_coherent_entry_sum=str(Q(sum_weighted,den)),
                                 open_unweighted_coherent_entry_sum=str(sum_unweighted/den),
                                 open_positive_fourier_path_sum=str(Q(sum_positive,den)),
                                 accepted_cyclic_words=cyclic_count,
                                 cyclic_coherent_trace_absolute_sum=str(Q(cycle_coherent,den)),
                                 cyclic_positive_fourier_path_sum=str(Q(cycle_bound,den))))
        limits.append(dict(transitions=m,all_word_frozen_input_column_bound=str(expected),
                           exact_weighted_fourier_path_mass=str(global_weighted),variants=variants))
    # Counterexample to summing per-word operator suprema and replacing
    # that sum by the full matrix's maximum column sum.
    Mbad=[[0,0,0,0],[0,0,0,0],[1,0,0,0],[0,1,0,0]]
    first=max(Mbad[2][0],Mbad[2][1])
    second=max(Mbad[3][0],Mbad[3][1])
    maxcol=max(map(sum,zip(*Mbad)))
    need(first+second==2 and maxcol==1,"cannot interchange per-word sup and sum")
    return dict(fourier_labels=LABELS,exact_balanced_toy_weights=list(map(str,w)),
                signed_weighted_matrix_numerators=M,matrix_entry_denominator=D,
                weighted_column_sums=list(map(str,columns)),column_envelope=list(map(str,envelopes)),
                neutral_endpoint_unweighting_factor=str(weight_ratio),
                traversed_fourier_paths=paths,exact_masked_word_matrices=record_matrices,
                fixtures=limits,
                supremum_sum_counterexample=dict(input_fiber_modes=[0,1],two_output_fibers=[[2],[3]],
                                               matrix=Mbad,sum_of_word_suprema=first+second,
                                               single_fixed_input_column_max=maxcol))


def main():
    modes=native_modes()
    print(json.dumps(dict(
        finite_native_wiener_and_rational_boxes=constants(modes),
        exact_qsqrt2_balanced_geometry=geometry(modes),
        toy_weighted_fourier_path_sum=path_controls(),
        scope="Exact arithmetic finite controls only; neither analytic anisotropic operator convergence nor a native fixed-map asymptotic is certified."
    ),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
