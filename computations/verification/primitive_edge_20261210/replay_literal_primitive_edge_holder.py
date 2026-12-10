#!/usr/bin/env python3
"""Exact finite arithmetic certificates; multiprecision numerical exponent is illustrative.
No orbit computed at microscopic distance, no proof by fitting a slope, no quantum trace.
"""
from fractions import Fraction as Q
from decimal import Decimal as D, localcontext
from pathlib import Path
import math, json, hashlib
from replay_primitive_edge_normalization import need, add,mul,ct,sc,cosq,sinq,gs,trigpair

def exact_hessian():
    r=mul(add(ct(1),sc(-1,cosq(7))),add(ct(1),cosq(1)))
    rs={k:gs(1 if k[0]%2==0 else -1,z) for k,z in r.items()}
    co=trigpair(0,1,(-Q(3,10),-Q(2,5)))
    g=add(add(add(cosq(7),sc(Q(1,10),r)),sc(Q(1,100),mul(r,sinq(1)))),
          add(sc(Q(1,100),mul(rs,co)),ct(-Q(1,10))))
    b={}
    for x,y in [(0,0),(1,0),(0,1),(1,1)]:
        def term(k,l):return g[(k,l)][0]*(1 if (x*k+y*l)%2==0 else -1)
        def sim(k,l):return g[(k,l)][1]*(1 if (x*k+y*l)%2==0 else -1)
        for pol in [lambda k,l:k,lambda k,l:l]:
            need(sum(sim(k,l)*pol(k,l) for k,l in g)==0)
        zz=[sum(-4*term(k,l)*w(k,l) for k,l in g)
            for w in [lambda k,l:k*k,lambda k,l:k*l,lambda k,l:l*l]]
        need(zz[1:]==[0,0]);b[x,y]=zz[0]
    need([b[i] for i in [(0,0),(0,1),(1,0),(1,1)]]==
          [Q(n,125) for n in [-19606,-19594,24306,24894]])
    return b

def atan(z):
    p=z;s=z;n=0
    while abs(p)>D(10)**-190:
        n+=1;p=-p*z*z;s+=p/D(2*n+1)
    return s
def exp_bounds(x,h=24):
    term=Q(1);total=term
    for j in range(1,h+1):
        term=term*x/j;total+=term
    first=term*x/(h+1)
    return total,total+first/(1-x/(h+2))
def run():
    bs=exact_hessian();kmax=Q(1,10**12);y=3000*kmax
    # e^y -1 <= y/(1-y) for 0<=y<1.
    kickdiff=y/(1-y);eta=Q(22,10**9);delta=Q(1,10**7)
    need(7*kickdiff<eta and kickdiff<Q(31,10**10))
    rt2lo,rt2hi=Q(1414213562,10**9),Q(1414213563,10**9)
    need(rt2lo**2<2<rt2hi**2)
    smin=1/rt2hi-delta;smax=1/rt2lo+delta
    need(Q(1)+smax*smax<Q(13,10)**2)
    need(3+4*smin>5 and 3+4*smin-2*eta>5)
    need(delta/25+4*eta/(5-2*eta)<delta)
    need(4*delta+2*eta<(3+2*rt2lo)*delta)
    pi0=Q(333,106);pi1=Q(355,113)
    hdiff=200000*(Q(13,10**5)+400*kmax);need(hdiff<27)
    # |u|^2=3/8. Coarse derivative bounds chosen uniformly in the coupling interval.
    need(Q(3,8)<Q(62,100)**2)
    Derr=Q(62,100)*Q(13,10)*(27*(1+kickdiff)+3000*kickdiff)
    need(Derr<30)
    for p in [(0,0),(1,0)]:
        need(abs(bs[p])*pi0**2/2>700 and abs(bs[p])*pi0**2/2-Derr>600)
    N=40000;need(N*delta<1 and 1/(1-N*delta)<2)
    need(400*Q(613,1000)/(1-(3-2*rt2lo))<300)
    need(Q(613,1000)**2>Q(3,8))
    need(600*Q(1,10**4)/2*N-300>=900)
    # Certified normalized literal deficit interval. For t from 6 to 6+h,
    # (log Lambda)'=1/sqrt(t^2-4), Lambda>lambda.  1.76<log Lambda<1.77.
    tau=Q(1,10**80); hcoef=-2*bs[0,0]; h_max=hcoef*pi1*tau
    need(h_max<Q(1,10**70));need(Q(565,100)**2<32)
    need((6+h_max)**2-4<Q(566,100)**2)
    need(exp_bounds(Q(176,100))[1]<3+2*rt2lo)
    # Lambda=(t+sqrt(t^2-4))/2 < (6+h+5.66)/2.
    need(exp_bounds(Q(177,100))[0]>(6+h_max+Q(566,100))/2)
    need(hcoef*pi0/(Q(566,100)*Q(177,100))>98)
    need(hcoef*pi1/(Q(565,100)*Q(176,100))<100)
    with localcontext() as ctx:
        ctx.prec=180
        piD=16*atan(1/D(5))-4*atan(1/D(239));tauD=D(10)**-80
        lam=3+2*D(2).sqrt();b=-D(19606)*piD**2/125
        tr=6-4*tauD/(2*piD)*b
        La=(tr+(tr*tr-4).sqrt())/2
        norm=(1-lam.ln()/La.ln())/tauD
        need(D(98)<norm<D(100))
        val=str(+norm)[:44]
    return dict(exact_hessian_b_over_pi_sq=[str(bs[p]) for p in [(0,0),(1,0)]],
                signed_prefix_terms=N,rigorous_prefix_amplitude_floor="1200",
                edge_sup_strictly_below=300,certified_abs_D_gt=900,
                literal_exponent_deficit_over_tau_certified=["98","100"],
                illustrative_deficit_over_tau=val,
                self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                exclusions=["no sampling of true infinite orbit","no fixed-coupling Sobolev/quantum limit"])
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
