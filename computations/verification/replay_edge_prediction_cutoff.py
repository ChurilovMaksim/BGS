#!/usr/bin/env python3
"""Exact finite checks for the prediction cutoff and erasure experiment.
No external packages, numerical simulation of asymptotic Anosov/CLT claims, or Floquet spectrum.
"""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import hashlib
import json


def need(p,label):
    if not p:
        raise ArithmeticError(label)


def ceil(x): return -((-x.numerator)//x.denominator)
def pack(x,y,k):
    b=Q(10)**k
    return {"lower_units":(x*b).__floor__(),"upper_units":ceil(y*b),"unit":"10^"+str(-k)}
def sqrtbox(x,k):
    m=10**k
    a=isqrt(x.numerator*m*m//x.denominator)
    need(Q(a*a,m*m)<=x<Q((a+1)**2,m*m),"root enclosure")
    return Q(a,m),Q(a+1,m)
def arctanbox(n,k):
    v=sum((Q((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(k)),Q(0))
    vn=v+Q((-1)**k,(2*k+1)*n**(2*k+1))
    return min(v,vn),max(v,vn)

lo5,hi5=arctanbox(5,45)
lo239,hi239=arctanbox(239,16)
pi0,pi1=16*lo5-4*hi239,16*hi5-4*lo239
need(Q(3141592653589793,10**15)<pi0<pi1<Q(3141592653589794,10**15),"Machin pi guard")
root0,root1=sqrtbox(Q(2),65)
# log(3+2sqrt2) = 2 atanh(1/sqrt2) = sqrt2 sum_k 2^-k/(2k+1).
s=sum((Q(1,2**k*(2*k+1)) for k in range(220)),Q(0))
h0,h1=root0*s,root1*(s+Q(2,2**220*441))
need(h0>Q(176274,100000) and h1<Q(176275,100000),"bare log enclosure")
V0=Q(62677248488,32000000)*pi0**2
V1=Q(62677248488,32000000)*pi1**2
tau=Q(1,10**80)
ratio=Q(1,10**61)
err1=Q(24,100)*ratio**3/(1-ratio)
err2=Q(2)*ratio**3/(1-ratio)
need(err1<Q(25,10**185) and err2<Q(21,10**184),"analytic Cauchy constants")
gap0,gap1=V0*tau**2/2-err1,V1*tau**2/2+err1
sig0,sig1=V0*tau**2-err2,V1*tau**2+err2
hp0,hp1=h0-gap1,h1-gap0
need(0<gap0<gap1<h0 and sig0>0,"physical strict signs")
cc0,cc1=gap0/(2*h1*hp1),gap1/(2*h0*hp0)
lg0,lg1=2*hp0**3/sig1,2*hp1**3/sig0
w0=sqrtbox(1/lg1,112)[0]
w1=sqrtbox(1/lg0,112)[1]
pressure={
    "bare_variance_VB":pack(V0,V1,13),"bare_exponent_h_star":pack(h0,h1,15),
    "literal_h_star_minus_h":pack(gap0,gap1,170),"literal_stretch_variance":pack(sig0,sig1,169),
    "literal_center_coeff_minus_bare":pack(cc0,cc1,170),
    "literal_width_over_sqrt_logN":pack(w0,w1,92),
    "literal_logN_for_width_one":pack(lg0,lg1,-143),
}

def tent_guard(N):
    L=isqrt(N)
    u=[max(0,L-min(a,N-a)) for a in range(N)]
    S=sum(t*t for t in u)
    G=sum((u[(a+1)%N]-u[a])**2 for a in range(N))
    need(3*S==2*L**3+L and G==2*L,"native tent norm/difference")
    ss=[i for i,t in enumerate(u) if t]
    cor=[sum(u[s]*u[(s-d)%N] for s in ss) for d in range(N)]
    # Coefficient in z^d of the squared overlap polynomials, summed over position shifts.
    direct=[0]*N
    shifts=0
    for a in range(N):
        b=[(s,u[s]*u[(s-a)%N]) for s in ss if u[(s-a)%N]]
        if b:
            shifts+=1
            need(min(a,N-a)<=2*L,"actual covariant position measurement support")
        for t,bt in b:
            for s,bs in b:
                direct[(s-t)%N]+=bs*bt
    need(direct==[t*t for t in cor] and direct[0]==S*S,
         "full exact Fourier marginal and total POVM mass")
    # Fourier difference is alternate expression for difference of independent samples.
    # Position <=2L/N, expected momentum^2 <=4 G/(16 S), via circular triangle.
    sq=Q(4*L*L,N*N)+Q(G,4*S)
    need(sq<Q(8,N),"covariant measurement localization")
    return {"N":N,"L":L,"C0":S,"total_integer_weight":S*S,
            "nonzero_position_offsets":shifts,"squared_error_guard_times_N":str(N*sq)}
tents=[tent_guard(n) for n in (3,7,9,17,31,65,81,257)]

def mm(X,Y):
    return tuple(tuple(sum((X[i][k]*Y[k][j] for k in range(len(Y))),0)
                        for j in range(len(Y[0]))) for i in range(len(X)))
def sm(c,X): return tuple(tuple(c*t for t in row) for row in X)
def summ(*args):
    return tuple(tuple(sum(A[i][j] for A in args) for j in range(len(args[0][0])))
                 for i in range(len(args[0])))
def trace(X): return sum(X[i][i] for i in range(len(X)))
I=((1,0),(0,1))
A=((3,-4),(-2,3))
def alias(n):
    M=I
    for j in range(1,100000):
        M=mm(M,A)
        if all((M[a][b]-I[a][b])%n==0 for a in range(2) for b in range(2)):
            break
    else:
        raise ArithmeticError("order not found for selected finite test")
    k,l=M[0]
    need(l!=0 and l%n==0 and (k-1)%n==0,"whole cell matches integer number of turns")
    need(all((k*q+l*p-q)%n==0 for q in range(n) for p in range(n)),
         "sampled phase equals coordinate at every discrete point")
    return {"N":n,"order":j,"second_turns":str(l//n),
            "first_frequency_modN":k%n}
aliases=[alias(n) for n in (3,5,7,9,13,17,23,31,41,65)]
need(aliases[2]["order"]==3 and aliases[2]["second_turns"]=="-20","native seven-point alias")

# Independent exact Personick MSE test, with noncommuting rational input states and a non-PVM.
Z0=((1,0),(0,0));Z1=((0,0),(0,1))
Xp=sm(Q(1,2),((1,1),(1,1)));Xm=sm(Q(1,2),((1,-1),(-1,1)))
states=[Z0,Z1,Xp,Xm]; f=list(map(Q,[1,0]))+[Q(7,8),Q(1,8)]
measure=[sm(Q(1,2),S) for S in states]
y=[Q(1,3),Q(2,3),Q(0),Q(1)]
T=sm(Q(1,2),summ(*(sm(x,S) for x,S in zip(f,states))))
need(summ(*measure)==I,"native POVM normalization in estimator identity test")
need(mm(T,Xp)!=mm(Xp,T),"noncommuting test not reducible to classical basis")
eig=[(Q(13,16),sm(Q(1,10),((9,3),(3,1)))),
     (Q(3,16),sm(Q(1,10),((1,-3),(-3,9))))]
need(summ(*(sm(e,P) for e,P in eig))==T and all(mm(P,P)==P for e,P in eig),
     "rational spectral resolution")
risk=sum(Q(1,4)*(x-z)**2*trace(mm(S,M))
         for x,S in zip(f,states) for z,M in zip(y,measure))
optimal=sum(t*t for t in f)/4-trace(mm(T,T))/2
gap=sum(Q(1,2)*(e-z)**2*trace(mm(P,M))
        for e,P in eig for z,M in zip(y,measure))
pvmrisk=sum(Q(1,4)*(x-e)**2*trace(mm(S,P))
            for x,S in zip(f,states) for e,P in eig)
need(optimal==pvmrisk and gap>0 and risk==optimal+gap,
     "finite squared loss optimum and eigenvalue-coupling identity")

# Exact finite erasure model with maximally mixed data prior on nine levels.
probs=[Q(1,2),Q(1,3),Q(1,6)]; dims=[3,2,1]; N=9; H=3; p=Q(1,3)
scores=[[Q(3),Q(-1),Q(7)],[Q(2),Q(5),Q(-3)],[Q(-4),Q(2),Q(1)]]
def mean(v): return sum(s*z for s,z in zip(probs,v))
def td(v): return tuple(z for z,d in zip(v,dims) for _ in range(d))+(mean(v),)*H
def mul(xs):
    a=1
    for x in xs: a*=x
    return a
words=0
from itertools import product
for d in range(1,6):
    for ids in product(range(3),repeat=d):
        ts=[td(scores[i]) for i in ids]
        lhs=sum(mul(row) for row in zip(*ts))/N
        rhs=(1-p)*sum(probs[k]*mul(scores[i][k] for i in ids) for k in range(3)) \
            +p*mul(mean(scores[i]) for i in ids)
        need(lhs==rhs,"exact finite flagged matrix moments")
        words+=1

out={"schema":"bgs-single-copy-gaussian-prediction-cutoff-v1",
     "arithmetic":"exact integer/fraction; rigorous Machin, atanh and square-root enclosures",
     "perturbed_pressure_clock":pressure,
     "native_tent_exact_fourier_marginal_and_localization":tents,
     "bare_grid_versus_continuous_aliases":aliases,
     "noncommuting_mse_test":{"eigenvalues":[str(e) for e,P in eig],
        "optimal":str(optimal),"general_povm_risk":str(risk),"coupling_gap":str(gap)},
     "finite_nine_level_erasure":{"prior":[str(t) for t in probs],"erased_fraction":str(p),
                                  "ordered_score_words_through_degree_five":words},
     "scope":"analytic Gibbs chaos, all-POVM asymptotics and the Gaussian shape are not finite simulations; literal onset requires enormous log N",
     "replay_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
print(json.dumps(out,indent=2,sort_keys=True))
