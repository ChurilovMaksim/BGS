#!/usr/bin/env python3
"""Exact finite checks of shared-flag reverse channels/mixed words, plus a clearly
labeled soluble finite random-stretch example. No simulation of the physical CLT."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from math import comb
from pathlib import Path
import json


def need(x,key):
    if not x:
        raise ArithmeticError(key)
def prod(xs):
    a=1
    for v in xs: a*=v
    return a
def fixedfrac(x,k=7):
    n=x.numerator*10**k//x.denominator
    return {"lower_units":n,"upper_units":n+(Q(n,10**k)<x),"unit":"10^-"+str(k)}

s=[(Q(1,2),Q(1,2)),(Q(1,3),Q(2,3)),(Q(1,4),Q(3,4))]
pl=[Q(1,8),Q(1,4),Q(3,8),Q(1,4)] # probability of revealing exactly l=0,1,2,3 letters
D=192
prefixes=[(l,a) for l in range(4) for a in product(range(2),repeat=l)]
words=list(product(range(2),repeat=3))
prior=lambda a: prod(s[i][v] for i,v in enumerate(a))
dims={(l,a):D*pl[l]*prior(a) for l,a in prefixes}
need(all(d.denominator==1 and d>0 for d in dims.values()) and sum(dims.values())==D,"exact disjoint Hilbert space dimensions")
# Diagonal density (one number per individual coordinate of a prefix block).
conditional={w:{b: (pl[b[0]]/dims[b] if w[:b[0]]==b[1] else Q(0)) for b in prefixes} for w in words}
need(all(sum(v[b]*dims[b] for b in prefixes)==1 for v in conditional.values()),"all physical test states normalized")
need(all(sum(prior(w)*conditional[w][b] for w in words)==Q(1,D) for b in prefixes),"test prior exactly maximally mixed")
reverse_tests=0
for w in words:
    for (l,a) in prefixes:
        actual=prior(w)*conditional[w][(l,a)]
        plow=pl[l]*prior(a)
        qlow=plow/dims[(l,a)]
        rhs=qlow * prod(s[i][w[i]] for i in range(l,3)) if w[:l]==a else Q(0)
        need(actual==rhs,"joint conditional suffix factorization, not marginal-only")
        readout_mass=conditional[w][(l,a)]*dims[(l,a)]
        need(readout_mass==(pl[l] if a==w[:l] else 0),"quantum to classical flag + prefix simulation")
        prepared=readout_mass/dims[(l,a)]
        need(prepared==conditional[w][(l,a)],"classical to quantum reverse simulation")
        reverse_tests+=1

# Native meaning of centered binary scores; observed prefix predicts truth, erased mean=zero.
f=[[Q(0)-t[1],Q(1)-t[1]] for t in s]
V=[t[0]*t[1] for t in s]
alive=[sum(pl[i+1:]) for i in range(3)]
T={(i,b):D*sum(prior(w)*f[i][w[i]]*conditional[w][b] for w in words)
   for i in range(3) for b in prefixes}
need(all(T[i,(l,a)]==(f[i][a[i]] if i<l else 0) for i in range(3) for l,a in prefixes),"exact finite predictor values")
def moment(ids):
    return sum(dims[b]/D*prod(T[i,b] for i in ids) for b in prefixes)
mixed={}
for i in range(3):
    for j in range(i+1,3):
        value=moment((i,i,j,j))
        need(value==V[i]*V[j]*alive[j],"shared Gaussian survival moment")
        fake=V[i]*V[j]*alive[i]*alive[j]
        need(value!=fake,"independent erasures yield a different answer")
        mixed[str((i,j))]={"shared":str(value),"independent_counterfactual":str(fake)}
count=0
for d in range(1,7):
    for I in product(range(3),repeat=d):
        pows=[I.count(i) for i in range(3)]
        expect=alive[max(I)] * prod(sum(s[i][v]*f[i][v]**pows[i] for v in range(2))
                                    for i in range(3))
        need(moment(I)==expect,"all repeated-clock centered words")
        count+=1

def binomtail(n,k):
    if k<=0: return Q(1)
    if k>n: return Q(0)
    # P(X>=k), X~Bin(n,1/2), exact.
    a=comb(n,k); total=a
    for j in range(k,n):
        a=a*(n-j)//(j+1)
        total+=a
    return Q(total,2**n)

# Soluble independent-stretch surrogate: increments 1 or 2 with equal probability:
# j0=3600, h=3/2, sigma=1/2, width=(sigma/h)*sqrt(j0)=20 discrete steps.
# Positive increments give P(K_b<=j)=P(j+Bin(j,1/2)>=b) EXACTLY.
b=5400; js=[3580,3600,3620]
p=[binomtail(j,b-j) for j in js]
need(Q(15,100)<p[0]<Q(17,100) and Q(49,100)<p[1]<Q(51,100)
     and Q(83,100)<p[2]<Q(86,100),"finite surrogate critical probabilities")
branches=[p[0],p[1]-p[0],p[2]-p[1],1-p[2]]
need(sum(branches)==1 and min(branches)>0,"nested exact stopping-time flags")
out={"schema":"bgs-multiple-critical-times-shared-erasure-v1",
    "finite_quantum_test":{"levels":D,"input_alphabet":list(map(len,s)),"words":len(words),
     "prefix_blocks":len(prefixes),"prior":[list(map(str,t)) for t in s],
     "prefix_length_probabilities":list(map(str,pl)),
     "two_channel_and_joint_suffix_block_checks":reverse_tests,
     "all_ordered_centered_matrix_words_through_degree_six":count,
     "repeated_clock_mixed_moments":mixed},
    "exact_finite_stretch_surrogate":{"increments":[1,2],"equiprobable":True,
      "threshold":b,"central_clock":3600,"width":20,"sampled_clocks":js,
      "cumulative_erasure":list(map(fixedfrac,p)),"first_erased_index_probabilities":list(map(fixedfrac,branches))},
    "scope":"exact illustrative finite models; not a simulation of literal physical Gaussian fluctuations, Borel conditioning, dynamical distortion, or the large-N theorems",
    "replay_sha256":sha256(Path(__file__).read_bytes()).hexdigest()}
print(json.dumps(out,indent=2,sort_keys=True))
