#!/usr/bin/env python3
"""Covariance of the leading cosine/sine edge: exact quadratic-field
coefficient sums with a certified infinite dual-orbit tail (no random samples)."""
from functools import lru_cache
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import hashlib,json
import replay_edge_sine_variance as sine

coeff, atan_bounds, fixed_positive, need = sine.coeff, sine.atan_bounds, sine.fixed, sine.need

def fixed(q,d,up=False):
    return fixed_positive(q,d,up) if q>=0 else '-'+fixed_positive(-q,d,not up)

T=lambda v:(3*v[0]+2*v[1],4*v[0]+3*v[1])
Ti=lambda v:(3*v[0]-2*v[1],-4*v[0]+3*v[1])
def key(v):return (2*v[0]*v[0]+v[1]*v[1],*v)
@lru_cache(maxsize=200000)
def rep(v):
    while True:
        t=min([v,T(v),Ti(v)],key=key)
        if t==v:return v
        v=t

def mulq(a,b,c,d):
    return a*c+2*b*d,a*d+b*c

def run(R):
    c={(k,l):coeff(k,l) for k in range(-9,10) for l in (-1,0,1) if coeff(k,l)!=(0,0)}
    V={};H={}
    for n,(x,y) in c.items():
        w=n[0]-n[1];r=rep(n)
        d=V.setdefault(r,[0,0]);d[0]-=w*y;d[1]+=w*x
    v22=Q(sum(x*x+y*y for x,y in V.values()),4000**2)
    need(v22==Q(3196587,160000),'sine variance')
    nextm=dict((n,n) for n in c);a,b=1,0
    cross_nonzero_last=0;z_hits=0;actual_pair_jumps=[]
    for d in range(R+1):
        cand=0
        for (k,l),(x,y) in c.items():
            for n,(z,w) in c.items():
                p,s=n;pp,ss=nextm[n]
                target=(k+pp,l+ss)
                if target==(0,0):
                    z_hits+=1;continue
                rr=rep(target)
                if d>=5 and rr in V and V[rr]!=[0,0]:
                    raise ArithmeticError('invariant-norm separation failed')
                f,g=mulq(-d*(8*k*p-4*l*s),
                         6*k*p+3*l*s-4*(k*s+l*p)-4*d*(l*p-k*s),a,b)
                aa=x*z-y*w;bb=x*w+y*z
                if d:aa*=2;bb*=2
                row=H.setdefault(rr,[0,0,0,0])
                row[0]+=aa*f;row[1]+=aa*g;row[2]+=bb*f;row[3]+=bb*g
                if rr in V and (aa or bb):
                    if any(V[rr]):cand+=1
        if cand:cross_nonzero_last=d
        actual_pair_jumps.append(cand)
        nextm={n:T(m) for n,m in nextm.items()}
        a,b=mulq(a,b,3,-2)
    dH=32*4000**2//2;U0=U1=C0=C1=0
    for rr,(x,y,z,w) in H.items():
        U0+=x*x+2*y*y+z*z+2*w*w
        U1+=2*(x*y+z*w)
        vx,vy=V.get(rr,(0,0))
        C0+=x*vx+z*vy;C1+=y*vx+w*vy
    return dict(support=len(H),zero_hits=z_hits,last_cross_native_hit=cross_nonzero_last,
                nonzero_native_pair_hits=actual_pair_jumps[:5],
                cos_raw=(Q(U0,dH**2),Q(U1,dH**2)),
                cross_raw=(Q(C0,4000*dH),Q(C1,4000*dH)),sine=v22)

def main():
    R=64
    ans=run(R)
    c5=run(4)['cross_raw']
    need(ans['cross_raw']==c5,'all higher cross terms absent')
    r=Q(1,5);E=16*r**(R+1)*(Q(28+25*(R+1),1-r)+Q(25*r,(1-r)**2))
    H=8*(28+2*(28*r/(1-r)+25*r/(1-r)**2))
    need(H<500 and E<Q(2,10**41),'l1 bounds')
    need(Q(2,5)**2*5**5-Q(14**2,5**5)-324>162,'cross-orbit invariant separation')
    D=10**250;sr=isqrt(2*D*D);lo,hi=Q(sr,D),Q(sr+1,D)
    need(lo*lo<2<hi*hi,'radical')
    a,b=atan_bounds(Q(1,5),110);c,d=atan_bounds(Q(1,239),40)
    p0,p1=16*a-4*d,16*b-4*c
    def physical(ab,power,err):
        a,b=ab
        vs=[(a+b*t)*p**power for t in (lo,hi) for p in (p0,p1)]
        return min(vs)-err,max(vs)+err
    tail=p1**4*(2*H*E+E**2)
    need(tail<Q(2,10**36),'cosine variance tail in physical units')
    bare_cos=physical(ans['cos_raw'],4,tail)
    bare_cross=physical(ans['cross_raw'],3,0)
    # Bidisk source sizes for normalized cos and sine. First-order Cauchy
    # costs are on a three-variable physical pressure; no sampled estimates.
    RR=Q(1,10**19);tau=Q(1,10**80)
    zs=Q(1,10**14);zc=Q(1,10**21)
    # 3e7 B / 3e14 cosine; actual bound in doc on complex t.
    wa=100*(10**11*2*RR+10**8*2*zs+10**15*2*zc)
    need(wa<Q(5,10000) and 9*wa/(1-wa)<Q(1,80),'joint future perturbation')
    cm=2*Q(6,100)/(zc**2)*tau/(RR-tau)
    sm=Q(6,100)/(zc*zs)*tau/(RR-tau)
    need(cm<Q(13,10**21) and sm<Q(61,10**29),'cosine/mixed Cauchy bounds')
    # Rigorous correlation sign and magnitude, using broad outward bounds.
    need(Q(5925)<bare_cos[0]-cm and bare_cos[1]+cm<5926,'literal cosine coarse bounds')
    need(Q(-19850,10**6)<bare_cross[0]-sm and bare_cross[1]+sm<Q(-19849,10**6),'literal cross coarse bounds')
    need(Q(183,10**7)**2*5926*198 < Q(19849,10**6)**2 and
         Q(19850,10**6)**2 < Q(185,10**7)**2*5925*197,'correlation magnitude bounds')
    def string_interval(rng,d):
        return [fixed(rng[0],d),fixed(rng[1],d,True)]
    cc=(bare_cos[0]-cm,bare_cos[1]+cm)
    cs=(bare_cross[0]-sm,bare_cross[1]+sm)
    out=dict(status='PASS',R=R,orbit_buckets=ans['support'],zero_mode_pair_hits=ans['zero_hits'],
             last_native_cross_hit_at_separation=ans['last_cross_native_hit'],
             native_cross_candidates_per_lag=ans['nonzero_native_pair_hits'],
             bare_cos_variance_enclosure=string_interval(bare_cos,32),
             bare_cross_covariance_enclosure=string_interval(bare_cross,32),
             bare_cross_coefficient_over_pi_cubed=list(map(str,ans['cross_raw'])),
             literal_cos_variance_enclosure=string_interval(cc,19),
             literal_cross_covariance_enclosure=string_interval(cs,26),
             literal_correlation_outward=['-0.0000185','-0.0000183'],
             cos_green_kubo_analytic_tail_bound_lt=str(Q(2,10**36)),
             trunc_histo_l1_tail_lt='2e-41',
             non_claim='Variance of logarithmic-time observation operators, not Floquet eigenphases.',
             self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__=='__main__':main()
