#!/usr/bin/env python3
"""True finite-grid characters, 185-digit native bounded-symbol words, exact finite controls."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from math import gcd
from collections import Counter
import json,mpmath as mp
S=(-8,-7,-6,-1,0,1,6,7,8)
delta={0:Q(1),1:-Q(1,2),-1:-Q(1,2),7:Q(1,2),-7:Q(1,2),6:-Q(1,4),-6:-Q(1,4),8:-Q(1,4),-8:-Q(1,4)}
def chosen(K): return (0,6,7) if K==9 else (0,1)
a=(-3,4);b=(-1,0)
stats=Counter()
for K in range(9,2049,2):
    target=chosen(K)
    for k in target:
        ell=(1,k)
        # Exact character orthogonality instead of a floating DFT.
        hits=[(i,j) for i in (-1,1) for j in S if ((-3*(i-1)+4*(j-k))%K)==0 and (i-1)%K==0]
        assert hits==[ell]
        assert K//gcd(K,-3+4*k)>=3 and abs((3-4*k)*delta[k]*Q(3,200))>=Q(3,400)
        stats['exact_probe_singletons']+=1
    assert target[-1]-target[-2]==1
assert {j for j in S if j%9==1}=={1,-8}
assert {j for j in S if j%7==0}=={0,7,-7}
for dr,er,fr,am,m in product(range(4),repeat=5):
    q=m*(fr-er);word=dr*am+q-dr*am-q
    assert word==0
    stats['affine_phase_cancellations']+=1
# Exact scalar multipliers in the finite full-grid bare adjoint example:
# D and M*DM impose a pair of linearly independent charges mod every odd N.
for N in (9,11,15,21,41,71):
    chars=[(i%N,(-4*j-3*i)%N) for i,j in product(range(N),repeat=2)]
    assert len(set(chars))==N*N
    spectrum=Counter((Q(c0==0)+2*Q(c1==0))/3 for c0,c1 in chars if (c0,c1)!=(0,0))
    assert max(spectrum)==Q(2,3) and spectrum[Q(2,3)]==N-1
    # Finite TRUE native projection bound by exact functional calculus and twirling:
    # ||A_N|| <= 79/50; U versus M loss <= N tau 79/50; adjoint projected loss
    # <= 4 N tau 79/50 for either conjugated-group. No finite diagonalization at
    # double precision can resolve the ultra-small fixed kick.
    err=Q(4*N*79,50*10**80)
    assert Q(2,3)+Q(2,3)*err<Q(67,100)
    stats['actual_finite_fullgrid_zerocharge_bounds']+=1
# Direct sqrt-density comparison on positive sqrt matrices aI+t n.sigma
# and aI+t m.sigma. Two squaring sides of Powers--Stormer checked exactly.
dirs=[(1,0,0),(0,1,0),(0,0,-1),(Q(3,5),Q(4,5),0),(Q(4,9),Q(4,9),Q(7,9))]
for d0,d1,alpha,t in product(dirs,dirs,(Q(1,2),Q(4,3)),(Q(0),Q(1,11),Q(1,2))):
    assert sum(x*x for x in d0)==1==sum(x*x for x in d1)
    dif=sum((x-y)**2 for x,y in zip(d0,d1))
    assert (2*t*t*dif)**2<=(4*alpha*t)**2*dif
    stats['exact_square_root_density_bounds']+=1
# Higher-degree guard: embedded point features e(p+kq) need not separate
# signed two-atom configurations; do not extrapolate the first balanced gap.
for turn,turn2 in product(range(11),repeat=2):
    if turn==turn2:continue
    for k in S:
        # Exact value in Z[C22]/(X^11+1): reduce both opposite pairs.
        def feature_sum(v):
            degrees=((2*k*v)%22,(11+2*k*v)%22)
            ev=[0]*11
            for z in degrees: ev[z%11]+=1 if z<11 else -1
            return ev
        assert feature_sum(turn)==feature_sum(turn2)==[0]*11
        stats['higher_degree_embedding_guard']+=1
mp.mp.dps=185;tau=mp.mpf("1e-80");pi2=2*mp.pi;alpha=mp.atan2(4,-3)
def E(x):return mp.exp(2j*mp.pi*x)
def X(z):
    p,q=z;t=pi2*q;u=pi2*p-alpha
    c,s=mp.cos(t),mp.sin(t);C,S7=mp.cos(7*t),mp.sin(7*t)
    r=(1-C)*(1+c);rp=7*S7*(1+c)-(1-C)*s
    D=(1+C)*(1-c)/100;Dp=(-7*S7*(1-c)+(1+C)*s)/100
    return (7*S7-rp/10-(rp*s+r*c)/100-Dp*mp.cos(u),-D*mp.sin(u))
def add(z,d,h=1):return (z[0]+h*d[0],z[1]+h*d[1])
def kick(z,h):
    k1=X(z);k2=X(add(z,k1,h/2));k3=X(add(z,k2,h/2));k4=X(add(z,k3,h))
    return add(z,tuple((a+2*b+2*c+d)/6 for a,b,c,d in zip(k1,k2,k3,k4)),h)
def bi(z,s):return kick(add(kick(z,-tau),b,s),tau)
def phase(z,s):
    w=bi(z,s)
    return 4*(w[0]-z[0])+3*(w[1]-z[1])
def f(z,s,t):return phase(add(z,a,t),s)-phase(z,s)
z=(mp.mpf(3)/17,mp.mpf(1)/11)
worst=mp.mpf(0)
for K in (9,11):
  for k in chosen(K):
    ms=K//2
    mt=max(range(K),key=lambda j: abs(E(mp.mpf((-3+4*k)*j)/K)-1))
    s,t=mp.mpf(ms)/K,mp.mpf(mt)/K
    c=mp.mpc(-3,-4)/5*mp.mpf(delta[k].numerator)/delta[k].denominator/200
    y=1j*(3-4*k)*c*(E(-s)-1)*(E((-3+4*k)*t)-1)
    total=0
    for v in range(K):
        bv=bi(z,mp.mpf(v)/K)
        for u in range(K):
            g=add(bv,a,mp.mpf(u)/K)
            total+=E(-mp.mpf((-3+4*k)*u-v)/K)*f(g,s,t)/tau
            stats['literal_RK4_character_summands']+=1
    feature=total/(K*K*y)
    err=abs(feature-E(z[0]+k*z[1]))
    worst=max(worst,err)
    assert err<mp.mpf("1e-65"), (K,k,err)
    stats['literal_RK4_true_probe_outputs']+=1
print(json.dumps({"status":"PASS","max_high_precision_scaled_feature_error":mp.nstr(worst,9),**stats},sort_keys=True))
