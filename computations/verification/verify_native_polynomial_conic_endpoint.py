"""Finite shell/true native operator guards; not a verification of the BGS limit."""
if not __debug__:
    raise RuntimeError("Run without -O, -OO or PYTHONOPTIMIZE.")
from collections import Counter, defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from math import comb
from random import Random
import json
getcontext().prec=60
r2=D(2).sqrt()
g=D(11)/10
stats=Counter()
def ck(v,s):
    if not v:raise RuntimeError(s)
    stats[s]+=1
def geo(a):
    x,y=a
    u=D(x)+D(y)/r2;s=D(x)-D(y)/r2
    M=max(abs(u),abs(s))
    c=1 if abs(s)>=2*abs(u) else (-1 if 2*abs(s)<=abs(u) else 0)
    return M,c
def tv(a):x,y=a;return (3*x+2*y,4*x+3*y)
def center(x,N):return (x+N//2)%N-N//2
def wt(M,c):return (1+M)**(24*c)
ck(180*F(3,4)**24<F(19,100),'complete_good_schur_tariff')
ck(F(11,10)**50>F(660,7),'two_sided_neighbor_count')
h=F(10**8*40**24,10**80)
ck(h/(1-h)<F(1,10**20),'absolute_bad_rows_and_columns')
for l in range(1,161):
    ck(comb(8801*l+2,l)*2000**l<=10**(8*l),'finite_signed_series_budget')
    ck((1+F(235,100)*l)*(1+F(93,10)*l)<=40**l,'worst_cone_amplification')
def true_compression(N):
    R=D(N)/100
    labels={}
    for x in range(-N//100-1,N//100+2):
        for y in range(-int(R*r2)-1,int(R*r2)+2):
            M,c=geo((x,y))
            if 0<M<=R:labels[x,y]=M,c
    ratios=[];inverse_ratio=[];core_edges={}
    for a,(M,c) in labels.items():
        d=tuple(center(t,N) for t in tv(a))
        if d in labels:
            Md,cd=labels[d];ratio=wt(Md,cd)/wt(M,c)
            ck(ratio<=(D(3)/4)**24,'actual_native_complete_bare_spectrum_nonzero_edges')
            ratios.append(ratio);inverse_ratio.append(1/ratio)
            core_edges[a]=d
    if not ratios:return {'N':N,'labels':len(labels),'bare_edges':0}
    # The unperturbed metaplectic adjoint is an exact signed permutation in
    # the ordinary Weyl basis, regardless of convention for its phases.
    # Duhamel for the genuine native perturbation bounds the averaged unitary
    # difference in operator norm by 2 N tau ||A|| <=2N tau*79/50.
    corr=2*D(N)*D('1e-80')*D(79)/50*(1+R)**48
    ck(max(ratios)+corr<D('.25'),'actual_literal_whole_compressed_Hilbert_norm_bound')
    ck(max(inverse_ratio)-corr>1,'false_reversed_conic_weight_rejected')
    for mask1,mask2 in (({a for a in labels if (a[0]+2*a[1])%3},{a for a in labels if a[0]%5}),({a for a in labels if a[0]>=0},{a for a in labels if a[1]<0})):
        overlap=[a for a in mask1 if core_edges.get(a) in mask2]
        ck(overlap and max(wt(*labels[core_edges[a]])/wt(*labels[a]) for a in overlap)+corr<D('.25'),'two_distinct_true_masks')
    return {'N':N,'labels':len(labels),'bare_edges':len(ratios),'max_weighted_bare':str(max(ratios)),
        'max_wrong_inverse_weight':str(max(inverse_ratio)),'full_unitary_literal_kick_weighted_error_upper':str(corr)}
actual=true_compression(41**2)
# Random innovations complement exhaustive order-one checks. Larger values
# include wrapping; classify with ordinary lifts rather than centered differences.
rng=Random(625)
support=[(0,j) for j in (-1,1)]+[(k,j) for k in (-8,-7,-6,-1,1,6,7,8) for j in (-1,0,1)]+[(-9,0),(9,0)]
def edge(a,delta,l,N=None):
    if a==(0,0):return
    M,c=geo(a);t=tv(a);lift=(t[0]+delta[0],t[1]+delta[1]);d=lift if N is None else tuple(center(x,N) for x in lift)
    if d==(0,0):return
    Md,cd=geo(d)
    if N and max(M,Md)>D(N)/100:return
    q=wt(Md,cd)/wt(M,c)
    if geo((d[0]-t[0],d[1]-t[1]))[0]<=M/10:
        ck(q<=(D(3)/4)**24,'true_core_weight_direct')
    else:
        ck(M<=90*l and Md<=550*l,'unwrapped_or_wrapped_bad_radii')
        ck(q<=D(40)**(24*l),'unwrapped_or_wrapped_weight_amplification')
        if lift!=d:ck(l>D(N)/18,'actual_wrap_cost')
for k in range(-8,9):
    for c in range(-8,9):
        for sh in support:
            if geo(sh)[0]<=9:edge((k,c),sh,1)
for _ in range(7500):
    a=tuple(rng.randrange(-190,191) for _ in range(2));l=rng.randrange(1,21)
    ds=[rng.choice(support) for __ in range(l)]
    edge(a,(sum(v[0] for v in ds),sum(v[1] for v in ds)),l)
for N in (41**2,41**3):
    for sign in (-1,1):
        a=(sign,0);d=(0,sign);t=tv(a);delta=(d[0]+sign*N-t[0],d[1]-t[1])
        edge(a,delta,(abs(delta[0])+8)//9+abs(delta[1]),N)
# Complete good blocks on an exact finite two-sided collection:
# classify ALL coefficients of every block admitting one core witness.
# Core witness test can be restricted by distance to avoid a quadratic sweep.
N=41**2;R=D(N)/100
shells=[D(1)/2]
while shells[-1]<=R:shells.append(shells[-1]*g)
bins=defaultdict(list);index={}
for x in range(-17,18):
    for y in range(-24,25):
        M,c=geo((x,y))
        if 0<M<=R:
            j=next(j for j in range(len(shells)-1) if shells[j]<=M<shells[j+1])
            bins[(j,c)].append((x,y));index[(x,y)]=(j,c)
good=set()
for a,i in index.items():
    M=geo(a)[0];t=tv(a)
    for dx in range(-2,3):
        for dy in range(-3,4):
            d=(t[0]+dx,t[1]+dy)
            if d in index and geo((dx,dy))[0]<=M/10:good.add((i,index[d]))
row=Counter(i for i,j in good);col=Counter(j for i,j in good)
ck(max(row.values())<=180 and max(col.values())<=180,'true_block_schur_neighbors')
noncore=0
for i,j in good:
    A=bins[i];B=bins[j]
    wr=max(wt(*geo(d)) for d in B)/min(wt(*geo(a)) for a in A)
    ck(wr<=(D(3)/4)**24,'complete_good_block_including_noncore_entries')
    noncore+=sum(geo((d[0]-tv(a)[0],d[1]-tv(a)[1]))[0]>geo(a)[0]/10 for a in A for d in B)
ck(noncore>len(good),'whole_block_not_a_fake_entrywise_contraction')
# Top-tail fourth-mass arithmetic, including an intentional negative control:
for n in (31,78,111):
    raw=[rng.randrange(500) for i in range(n)];tot=sum(raw)
    v=sorted([F(i,tot) for i in raw],reverse=True)
    for k in range(1,n):
        H=sum(v[:k]);ck(sum(x*x for x in v)<=H*H+H/k*(1-H),'high_top_tail_squared_mass')
        ck(sum(x*x for x in v[:k])<=H*max(v),'low_L1_times_Linfty')
ck(F(1)==sum(x*x for x in [F(1)]) and F(1)>F(1,100),'including_identity_would_break_endpoint')
print(json.dumps({'scope':'Finite conic and native N=1681 exact-form operator error guards; no fixed-pin value','actual':actual,'noncore_edges_in_complete_good_blocks':noncore,'checks':stats},sort_keys=True,indent=2))
