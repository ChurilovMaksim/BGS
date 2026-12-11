#!/usr/bin/env python3
"""Exact strong-weight margins, lifted Bloch trace arithmetic, and Fejer tests."""
from collections import Counter, deque
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import ceil, factorial, gcd
import json


T=(3,2,4,3)
I=(1,0,0,1)
ETA=Q(4,5)
ZERO=(0,0)
JUMPS=((0,0),(1,0),(-1,0),(0,1),(0,-1))


def need(v,what):
    if not v:
        raise ArithmeticError(what)


def sign(x):
    return int(x>0)-int(x<0)


def qpair(a,b=0):
    return Q(a),Q(b)


def add2(x,y):
    return x[0]+y[0],x[1]+y[1]


def neg2(x):
    return -x[0],-x[1]


def sub2(x,y):
    return add2(x,neg2(y))


def scale2(x,z):
    return x[0]*z,x[1]*z


def mul2(x,y):
    return x[0]*y[0]+2*x[1]*y[1],x[0]*y[1]+x[1]*y[0]


def sgn2(x):
    a,b=x
    p,q=sign(a),sign(b)
    if not p:
        return q
    if not q or p==q:
        return p
    return p*sign(a*a-2*b*b)


def abs2(x):
    return x if sgn2(x)>=0 else neg2(x)


def le2(x,y):
    return sgn2(sub2(x,y))<=0


def max2(x,y):
    return y if le2(x,y) else x


def us(v):
    a,b=v
    return qpair(a,Q(b,2)),qpair(a,Q(-b,2))


def radius(v):
    return qpair(abs(v[0]),Q(abs(v[1]),2))


def pellQ(v):
    a,b=v
    return Q(a*a)-Q(b*b,2)


def weight_exp(v):
    u,s=us(v)
    return scale2(sub2(abs2(s),abs2(u)),8)


def act(A,v):
    a,b,c,d=A
    return a*v[0]+b*v[1],c*v[0]+d*v[1]


def mv_add(x,y):
    return x[0]+y[0],x[1]+y[1]


def mv_sub(x,y):
    return x[0]-y[0],x[1]-y[1]


def mv_scale(n,x):
    return n*x[0],n*x[1]


def mv_dot(x,y):
    return x[0]*y[0]+x[1]*y[1]


def mm(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h


def trp(A):
    a,b,c,d=A
    return a,c,b,d


def det(A):
    a,b,c,d=A
    return a*d-b*c


def adj(A):
    a,b,c,d=A
    return d,-b,-c,a


@lru_cache(maxsize=None)
def power(m):
    if not m:
        return I
    q=power(m//2)
    q=mm(q,q)
    return mm(T,q) if m%2 else q


def deck(m):
    a,b,c,d=power(m)
    return a-1,b,c,d-1


def exp_box(x,d):
    head=sum((x**j/factorial(j) for j in range(d+1)),Q(0))
    ratio=x/(d+2)
    need(0<=ratio<1,"geometric remainder in rational exponential interval")
    return head,head+x**(d+1)/factorial(d+1)/(1-ratio)


def native_modes():
    rr=Counter()
    for (a,x),(b,y) in product({0:2,7:-1,-7:-1}.items(),{0:2,1:1,-1:1}.items()):
        rr[a+b]+=x*y
    out=[]
    for a in range(-9,10):
        p=2000*int(abs(a)==7)+100*rr[a]-400*int(a==0)
        q=5*(rr[a+1]-rr[a-1])
        if p or q:
            out.append((a,0,abs(p)+abs(q)))
        if rr[a]:
            for l in (-1,1):
                out.append((a,l,5*abs(rr[a])))
    need(len(out)==32,"exact original native support")
    return out


def strong_margins():
    modes=native_modes()
    W0=Q(sum(w for _,_,w in modes),4000)
    W=Q(44,7)*Q(sum(w*(abs(a)+abs(l)) for a,l,w in modes),4000)
    need(W0==Q(117,100)<Q(79,50) and W==Q(16313,350)<50,
         "actual integer Fourier Wiener upper bounds")
    e3=exp_box(Q(1),15)[1]
    need(e3<3 and 3**144<10**69,"loose strong shift exponential radius")
    need(exp_box(Q(23,10),24)[1]<10 and 1440<63*23,
         "exact stronger e^144<10^63 at the literal time")
    rise=2*50*7*Q(10**63,10**80)
    series_parameter=9*50*Q(10**63,10**80)
    need(series_parameter<Q(1,2) and rise<Q(1,10**12),"rising Lie bound absorbed at literal time")
    need(2*110**2>154**2,"(8−1/7)·2√2 > 22")
    need(Q(1,7)*Q(4,5)-rise>Q(1,10),"remaining linear strong column damping")
    lam=qpair(3,2)
    linv=qpair(3,-2)
    cp=sub2(lam,qpair(1))
    cm=sub2(qpair(1),linv)
    need(mul2(cp,cm)==qpair(4) and le2(qpair(Q(4,5)),cm) and le2(cm,cp),
         "Pell reciprocal damping algebra")
    # Prove reciprocal sum by cross-multiplication, with positive coefficients.
    need(mul2(qpair(0,1),mul2(cp,cm))==add2(cp,cm),"periodic cap coefficient sum is sqrt(2)")
    min_count=0
    equals=[]
    for v in product(range(-18,19),repeat=2):
        if v==ZERO:
            continue
        u,s=us(v)
        D=add2(mul2(cp,abs2(u)),mul2(cm,abs2(s)))
        need(pellQ(v)!=0 and abs(pellQ(v))>=Q(1,2),"nonzero integer Pell gap")
        need(le2(qpair(0,2),D),"strong damping minimum on exact Q(sqrt2) grid")
        expenditure=scale2(D,8)
        need(le2(qpair(22+Q(max(map(abs,v)),10)),
                 sub2(expenditure,qpair(rise*max(map(abs,v))))),
             "strict e^-22 and linear weighted-column exponent")
        if D==qpair(0,2):
            equals.append(v)
        min_count+=1
    need(equals==[(-1,1),(1,-1)],"minimal Pell directions attained in the grid")
    for a,l,_ in modes:
        u,s=us((a,l))
        need(le2(abs2(u),qpair(9)) and le2(abs2(s),qpair(9)),
             "sharp actual insertion radius nine in each eigen-coordinate")
    need(exp_box(Q(160,91),22)[1]<Q(581,100)
         and sgn2(sub2(lam,qpair(Q(581,100))))>0,"log lambda > 160/91 by rational boxes")
    need(1-2*ETA/Q(160,91)==Q(9,100),"limiting central fraction exceeds nine percent")
    need(2 < Q(99,70)**2,"strict rational upper sqrt(2)")
    cap_exponent=ETA+Q(72,100)*Q(99,70)
    need(cap_exponent<Q(91,50) and 22*Q(9,100)-Q(91,50)==Q(4,25),
         "rational strong central exponent gap at least 0.16 asymptotically")
    need(exp_box(Q(23,10),24)[1]<10
         and Q(3,4)*Q(23,10)-2*ETA==Q(1,8),"rational tail exponent margin")
    # N<=m, K>=ceil(m/100) gives e*104*N*|t|/(K+1)<10^-75.
    need(3*104*100<10**5 and Q(104*100,10**80)<Q(1,2),
         "literal truncated-kick error at most two times ten to negative 75(K+1)")
    return dict(native_support=len(modes),W0_upper=str(W0),W_upper=str(W),
                rising_linear_exponent_upper=str(rise),tested_pell_directions=min_count,
                exact_minimum_direction_examples=equals,
                exact_minimum_qsqrt2_pair=(0,2),rational_floor_log_lambda="160/91",
                central_fraction_lower="9/100",asymmetric_endpoint_budget="72 sqrt(2) J + 16",
                cap_exponent_exact_rational_upper=str(cap_exponent),central_exponent_margin_floor="4/25",
                rational_floor_log10="23/10",tail_exponent_margin_floor="1/8")


def mod(v,Qn):
    return v[0]%Qn,v[1]%Qn


def class_key(L,w):
    Qn=abs(det(L))
    return mod(act(adj(L),w),Qn)


def characters(L):
    Qn=abs(det(L))
    A=adj(trp(L))
    gens=[mod(act(A,(1,0)),Qn),mod(act(A,(0,1)),Qn)]
    out=[ZERO]
    seen={ZERO}
    for v in out:
        for g in gens:
            x=mod(mv_add(v,g),Qn)
            if x not in seen:
                out.append(x)
                seen.add(x)
    need(len(out)==Qn and all(mod(act(trp(L),x),Qn)==ZERO for x in out),
         "exact determinant-sized compatible character group")
    return sorted(out)


def eps(N,x,n):
    return -1 if (x[0]*n[1]+x[1]*n[0]+N*n[0]*n[1])%2 else 1


def split(N,x):
    y=mod(x,N)
    w=tuple((a-b)//N for a,b in zip(x,y))
    need(x==mv_add(y,mv_scale(N,w)),"lift/fundamental-cell split")
    return y,w


def finite_jumps(N,v):
    y,w=split(N,v)
    for a in JUMPS:
        p=mv_add(v,a)
        vv=mod(p,N)
        # Genuinely signed but finite toy. Nonzero shifts may never touch
        # the identity residue. The gauge gives exact twisted equivariance.
        if a==ZERO:
            z=1 if y==ZERO else (3*y[0]+y[1])%3-1
        elif y==ZERO or vv==ZERO:
            z=0
        else:
            z=(2*a[0]+3*a[1]+y[0]+2*y[1])%5-2
        if z:
            yield p,z*eps(N,y,w)*eps(N,mv_add(y,a),w)


def restart_traces(N,m):
    L=deck(m)
    Qn=abs(det(L))
    golden={}
    reps={}
    signed_nonzero=0
    for gauge in (ZERO,(1,-2)):
        byclass=Counter()
        for x in product(range(N),repeat=2):
            start=mv_add(x,mv_scale(N,gauge))
            paths={start:1}
            for _ in range(m):
                nex=Counter()
                for s,a in paths.items():
                    for v,z in finite_jumps(N,act(T,s)):
                        nex[v]+=a*z
                paths={y:c for y,c in nex.items() if c}
            for v,z in paths.items():
                y,w=split(N,mv_sub(v,start))
                if y==ZERO:
                    wkey=class_key(L,w)
                    byclass[wkey]+=z*eps(N,start,w)
                    reps[wkey]=w
                    signed_nonzero+=int(z*eps(N,start,w)<0)
        if gauge==ZERO:
            golden=dict(byclass)
        else:
            need(dict(byclass)==golden,"root deck trace invariant under changing lift gauge")
    golden={q:a for q,a in golden.items() if a}
    return golden,reps,signed_nonzero,Qn


def clean_poly(P):
    return {i:a for i,a in P.items() if a}


def p_sum(P,R,offset=0,w=1,q=None):
    for i,a in R.items():
        P[(i+offset)%q]+=w*a


def p_mul(P,R,q):
    C=Counter()
    for i,a in P.items():
        for j,b in R.items():
            C[(i+j)%q]+=a*b
    return clean_poly(C)


def eval_classes(golden,reps,h,q):
    P=Counter()
    for c,a in golden.items():
        P[mv_dot(h,reps[c])%q]+=a
    return clean_poly(P)


def finite_fiber_product_trace(N,m,h,q):
    powers=[act(trp(power(j)),h) for j in range(m)]
    cells=list(product(range(N),repeat=2))
    steps=[]
    # Intertwining Gamma_h V = B_h Gamma_(T^T h). Thus the first
    # finite matrix on an input acts at (T^(m-1))^T h.
    for hs in reversed(powers):
        table={}
        for x in cells:
            vals=[]
            for v,a in finite_jumps(N,act(T,x)):
                y,w=split(N,v)
                vals.append((y,a*eps(N,y,w),mv_dot(hs,w)%q))
            table[x]=vals
        steps.append(table)
    out=Counter()
    for start in cells:
        states={(start,0):1}
        for st in steps:
            nex=Counter()
            for (x,e),a in states.items():
                for y,b,f in st[x]:
                    nex[y,(e+f)%q]+=a*b
            states={s:a for s,a in nex.items() if a}
        for (x,e),a in states.items():
            if x==start:
                out[e]+=a
    return clean_poly(out)


def finite_pi_trace(N,m,h,q):
    # The gauge pi_theta(e_v)=e(theta·v/N) W_v is not periodic as
    # a function of theta, unlike Gamma. Check its exact endpoint gauge too.
    powers=[act(trp(power(j)),h) for j in range(m+1)]
    delta=mv_sub(powers[-1],h)
    need(mod(delta,q)==ZERO,"compatible pi endpoint phase")
    full_q=q*N
    cells=list(product(range(N),repeat=2))
    steps=[]
    for j in reversed(range(m)):
        h0,h1=powers[j],powers[j+1]
        table={}
        for x in cells:
            vals=[]
            for v,a in finite_jumps(N,act(T,x)):
                y,w=split(N,v)
                out_exp=mv_dot(h0,v)-mv_dot(h1,x)
                vals.append((y,a*eps(N,y,w),out_exp%full_q))
            table[x]=vals
        steps.append(table)
    out=Counter()
    without_endpoint=Counter()
    for start in cells:
        states={(start,0):1}
        for st in steps:
            nex=Counter()
            for (x,e),a in states.items():
                for y,b,f in st[x]:
                    nex[y,(e+f)%full_q]+=a*b
            states={s:a for s,a in nex.items() if a}
        for (x,e),a in states.items():
            if x==start:
                f=(e+mv_dot(delta,start))%full_q
                need(f%N==0,"endpoint gauge recovers the periodic character exponent")
                out[f//N]+=a
                without_endpoint[e]+=a
    corrected=clean_poly(out)
    wrong=clean_poly(without_endpoint)
    for n in ((0,0),(1,0),(1,-1),(-1,1),(3,2)):
        v=mv_scale(N,n)
        alpha,w=split(N,v)
        need(alpha==ZERO and w==n and eps(N,ZERO,w)==((-1)**(N*n[0]*n[1]))
             and (mv_dot(h,v)%full_q)==N*(mv_dot(h,n)%q),
             "exact central eigenvalue including the ordinary-half sign")
    return corrected,wrong!={N*i:a for i,a in corrected.items()}


def poly_div(a,b):
    # Division by a monic integer polynomial; coefficients are ascending.
    a=a[:]
    d=len(b)-1
    need(b[-1]==1,"monic cyclotomic divider")
    Qp=[0]*max(0,len(a)-d)
    for i in range(len(a)-1,d-1,-1):
        v=a[i]
        if v:
            Qp[i-d]=v
            for j,c in enumerate(b):
                a[i-d+j]-=v*c
    while Qp and not Qp[-1]:
        Qp.pop()
    while a and not a[-1]:
        a.pop()
    return Qp,a


@lru_cache(maxsize=None)
def cyclotomic(n):
    P=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            P,R=poly_div(P,cyclotomic(d))
            need(not R,"exact recursive cyclotomic polynomial")
    return P


def at_root(P,q):
    a=[0]*q
    for i,x in P.items():
        a[i%q]+=x
    return poly_div(a,cyclotomic(q))[1]


def diamond(m,N):
    lo,hi=exp_box(ETA*m,36)
    # Exact Q(sqrt2) radius membership checked against both rational ends.
    bound=ceil(hi/N)+1
    out=[]
    for k in range(-bound,bound+1):
        for c in range(-2*bound,2*bound+1):
            w=(k,c)
            rr=scale2(radius(w),N)
            below=le2(rr,qpair(lo))
            above=le2(qpair(hi),rr)
            need(below or above,"rational exponential diamond boundary resolved")
            if below:
                out.append(w)
    return out


def fejer_and_inversion(N,m,L,q,theta,golden,reps,check_all,inside):
    fset=set(inside)
    dlo,dhi=exp_box(ETA*m,36)
    W=max(1,int(dlo/(2*N)))
    need(W==1 or 2*N*W<=dlo,"conservative Fejer bandwidth 2NR<=exp(eta m)")
    H=max(1,W-1)  # rectangular and not always square
    den=W*H
    base=[(i,j) for i in range(W) for j in range(H)]
    tent={}
    for i,j in product(range(-W+1,W),range(-H+1,H)):
        w=(i,j)
        need(w in fset,"Fejer rectangle support fits inside the diamond")
        tent[w]=(W-abs(i))*(H-abs(j))
    autoc=Counter(mv_sub(a,b) for a,b in product(base,repeat=2))
    need(autoc==tent and tent[ZERO]==den,"exact positive Fejer factorization normalized by area")
    need(sum(tent.values())==den**2,"Fejer peak equals rectangle area")
    need(len({class_key(L,w) for w in tent})==len(tent),"nonaliased Fejer support")
    # Taking the compatible-grid mean leaves a Laurent polynomial in the
    # two arbitrary center phases. The only possible term is the constant.
    center_phase_poly={mv_scale(-1,w):z for w,z in tent.items() if class_key(L,w)==ZERO}
    need(center_phase_poly=={ZERO:den},"exact mean for an arbitrary symbolic off-grid center")
    positive_sq=sum(Q(z,den)**2 for z in tent.values())
    need(positive_sq==Q(2*W*W+1,3*W)*Q(2*H*H+1,3*H) and positive_sq<=den,
         "Fejer normalized rectangular L2 bound")
    grid=(theta if len(theta)<=196 else theta[::max(1,len(theta)//21)])
    wrong_endpoint=0
    pi_grid=grid[:min(12,len(grid))]
    for h in grid:
        V=finite_fiber_product_trace(N,m,h,q)
        need(V==eval_classes(golden,reps,h,q),"exact compatible-grid Bloch trace in the group ring")
        if h in pi_grid:
            P,wrong=finite_pi_trace(N,m,h,q)
            need(P==V,"physical pi gauge agrees with periodic Bloch trace after endpoint correction")
            wrong_endpoint+=wrong
        square=Counter(mv_dot(h,a)%q for a in base)
        squarec={(-i)%q:c for i,c in square.items()}
        ph=Counter()
        for w,z in tent.items():
            ph[mv_dot(h,w)%q]+=z
        need(p_mul(square,squarec,q)==clean_poly(ph),"Fejer factorization at the exact compatible parameter")
    inverted=0
    if check_all:
        avg=Counter()
        avg_weighted_trace=Counter()
        avg_square=Counter()
        point=theta[len(theta)//3]
        for h in theta:
            ph=Counter()
            for w,z in tent.items():
                ph[mv_dot(mv_sub(h,point),w)%q]+=z
            p_sum(avg,ph,q=q)
            p_sum(avg_square,p_mul(ph,ph,q),q=q)
            p_sum(avg_weighted_trace,p_mul(ph,eval_classes(golden,reps,h,q),q),q=q)
        need(at_root(avg,q)==[q*den],"shifted Fejer discrete mean is exactly one")
        target_sq=Q(q*den**2)*positive_sq
        need(target_sq.denominator==1 and at_root(avg_square,q)==[int(target_sq)],
             "shifted Fejer discrete Parseval norm agrees with exact coefficient squares")
        expected=Counter()
        for w,z in tent.items():
            expected[mv_dot(point,w)%q]+=q*z*golden.get(class_key(L,w),0)
        need(at_root(avg_weighted_trace,q)==at_root(expected,q),
             "translated Fejer multiplied Bloch average selects the signed deck coefficients")
        witnesses=sorted(set(inside)|set(reps.values()))
        if q>200:
            witnesses=witnesses[::max(1,len(witnesses)//30)]
        traced={h:eval_classes(golden,reps,h,q) for h in theta}
        for w in witnesses:
            recovered=Counter()
            for h in theta:
                p_sum(recovered,traced[h],offset=-mv_dot(h,w),q=q)
            e=golden.get(class_key(L,w),0)
            need(at_root(recovered,q)==([q*e] if e else []),"exact cyclotomic deck Fourier inversion")
            inverted+=1
    return dict(Fejer_sides=(W,H),Fejer_denominator=den,Fejer_compatible_grid_checks=len(grid),
                exact_full_discrete_average_checked=check_all,coefficient_square_sum=str(positive_sq),
                symbolic_arbitrary_center_mean="1",
                recovered_coefficients_checked=inverted,physical_pi_gauge_checks=len(pi_grid),
                endpoint_gauge_needed_examples=wrong_endpoint)


def bloch_controls():
    fixtures=[]
    nonsquare=[]
    for m in range(1,7):
        L=deck(m)
        q=abs(det(L))
        QL=power(m)[0]+power(m)[3]-2
        need(q==QL and q>0,"exact deck determinant")
        theta=characters(L)
        g1=gcd(*L)
        need(q%g1==0 and (q//g1)%g1==0,"exact two Smith invariants")
        for v in product(range(-3,4),repeat=2):
            need(pellQ(act(L,v))==-q*pellQ(v),"deck lattice Pell product")
        for N in (3,5,7):
            inside=diamond(m,N)
            keys={class_key(L,w) for w in inside}
            distinct=len(keys)==len(inside)
            if (m,N)==(1,3):
                need(not distinct and (0,-1) in inside and (0,1) in inside
                     and act(L,(1,-1))==(0,2),"explicit first-clock finite collision, outside eventual theorem")
            else:
                need(distinct,"strong-radius diamond contains distinct deck classes on the tested regime")
            nonsquare.append(dict(m=m,N=N,deck_order=q,diamond_integer_reps=len(inside),
                                  distinct_deck_classes=len(keys)))
        if m<=4:
            for N in ((3,5) if m<=3 else (3,)):
                golden,reps,neg,Qn=restart_traces(N,m)
                need(Qn==q,"Bloch and lift use the same deck modulus")
                inside=diamond(m,N)
                checks=fejer_and_inversion(N,m,L,q,theta,golden,reps,True,inside)
                fixtures.append(dict(m=m,N=N,smith=(g1,q//g1),compatible_grid_size=len(theta),
                                     occupied_signed_deck_classes=len(golden),
                                     signed_lift_terms_with_negative_decoration=neg,**checks))
    need(any(x["Fejer_sides"][0]>1 and x["Fejer_sides"][1]>1 for x in fixtures)
         and any(x["endpoint_gauge_needed_examples"] for x in fixtures)
         and any(x["signed_lift_terms_with_negative_decoration"] for x in fixtures),
         "nontrivial rectangular Fejer and endpoint-gauge checks exercised")
    return dict(strong_diamond_counts=nonsquare,exact_Bloch_Fejer_fixtures=fixtures)


def main():
    print(json.dumps(dict(
        exact_strong_analytic_interface_margins=strong_margins(),
        finite_gauged_deck_Bloch_and_Fejer_controls=bloch_controls(),
        scope="Exact arithmetic finite controls; not a certification of analytic cap estimates or a full deck trace asymptotic."
    ),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
