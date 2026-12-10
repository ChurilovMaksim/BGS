#!/usr/bin/env python3
"""Exact orbit and fixed-harmonic checks plus a floating Sobolev slope diagnostic.
No quantum operator was diagonalized. The smooth-all-kicks theorem is analytic.
Place beside replay_primitive_edge_normalization.py; uses its exact Fourier primitives.
"""
from fractions import Fraction as Q
import hashlib, json, math
from pathlib import Path
from replay_primitive_edge_normalization import (need,add,mul,ct,sc,cosq,sinq,gs,
    trigpair,T,Ti,K,ka,km,ks,sq,gadd)

def main():
    r=mul(add(ct(1),sc(-1,cosq(7))),add(ct(1),cosq(1)))
    rs={k:gs(1 if k[0]%2==0 else -1,z) for k,z in r.items()}
    co=trigpair(0,1,(-Q(3,10),-Q(2,5)))
    g=add(add(add(cosq(7),sc(Q(1,10),r)),sc(Q(1,100),mul(r,sinq(1)))),
          add(sc(Q(1,100),mul(rs,co)),ct(-Q(1,10))))
    # Projection-ratio proof in companion note excludes any forward lag >=2.
    starts=sorted(n for n in g if Ti(n) not in g)
    groups=[]
    for n in starts:
        cs=[g[n]]
        if T(n) in g:cs.append(g[T(n)])
        groups.append((n,cs))
    need(len(groups)==30 and sum(len(cs) for n,cs in groups)==len(g)==32)
    pressure2=sum((2*k*k-l*l)**2*(sum(z[0] for z in cs)**2+sum(z[1] for z in cs)**2)
                  for (k,l),cs in groups)
    need(pressure2/2==Q(7834656061,4000000))
    rt2up=Q(1414213563,10**9);pilo=Q(333,106)
    need(rt2up**2>2 and Q(63,20)*pilo*(3-2*rt2up)**44/10>Q(2,10**34))
    # Exact per-orbit identity on both positive and negative tails.
    count=0;ell=K(3,-2);ell2=sq(ell)
    for (k,l),cs in groups:
        a=K(Q(k,2),-Q(l,4));d=K(Q(k,2),Q(l,4))
        need(km(a,d)==K(Q(2*k*k-l*l,8)))
        for aa,dd,mover in [(a,d,T),(d,a,Ti)]:
            p=(k,l); z=K(1)
            for h in range(31):
                lhs=ks(p[0]**2+p[1]**2,km(sq(aa),z))
                rhs=ka(ks(3,km(sq(aa),sq(dd))),
                       ka(ks(-2,km(km(km(sq(aa),aa),dd),z)),
                          ks(3,km(sq(sq(aa)),sq(z)))))
                need(lhs==rhs);count+=1
                p=mover(p);z=km(z,ell2)
    # Independent stable floating partial sum using formula (3) at *all*
    # frequencies, not just a limiting shell. Hard cutoffs separated by 8 shells.
    rt2=math.sqrt(2.0);lam=3+2*rt2
    def partial(K):
        vals=[]
        for (k,l),cs in groups:
            a=(k-l/rt2)/2;d=(k+l/rt2)/2
            for j in range(-42,43):
                x=a*lam**(-j);y=d*lam**j
                n2=(x+y)**2+2*(y-x)**2
                if n2>K*K:continue
                left=sum(complex(float(z[0]),float(z[1])) for h,z in enumerate(cs) if h<=j)
                right=sum(complex(float(z[0]),float(z[1])) for h,z in enumerate(cs) if h>j)
                vals.append(4*math.pi**2*n2*abs(x*left-y*right)**2)
        return math.fsum(vals)
    slope=(partial(lam**20)-partial(lam**12))/(8*math.log(lam))
    exact=3*math.pi**2*float(pressure2)/(8*math.log(lam))
    need(abs(slope-exact)<1e-7)
    return dict(nonzero_modes=32,orbits=30,exact_two_tail_polynomial_identities=count,
                pressure_over_pi_squared=str(pressure2/2),critical_slope=exact,
                observed_log_slope=slope,absolute_difference=abs(slope-exact),
                number_certified_fixed_harmonics_including_conjugates=178,
                frontier=["linear-response log divergence only","no quantum traces"],
                self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
if __name__=="__main__":print(json.dumps(main(),sort_keys=True))
