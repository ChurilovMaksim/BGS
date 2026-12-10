#!/usr/bin/env python3
"""Exact all-separation covariance of the normalized leading real quadrature.
Large dual-orbit indices separate into affine-in-D geometric blocks."""
from fractions import Fraction as Q
import hashlib,json
from pathlib import Path
from math import isqrt
import replay_edge_sine_variance as sine
import replay_edge_entire_covariance as orbit

coeff, atan_bounds, need = sine.coeff, sine.atan_bounds, sine.need
T, rep, mulq, fixed = orbit.T, orbit.rep, orbit.mulq, orbit.fixed

def plus(x,y): return (x[0]+y[0],x[1]+y[1])
def mul(x,y):return mulq(*x,*y)
def sc(a,x):return (a*x[0],a*x[1])
def qpow(a,n):
    if n==0:return (1,0)
    v=qpow(a,n//2);out=mul(v,v)
    return mul(a,out) if n%2 else out
def cadd(x,y):return tuple(a+b for a,b in zip(x,y))
def cinner(x,y):
    return plus(mul(x[:2],y[:2]),mul(x[2:],y[2:]))
def mon(g,a):return (g[0]*a[0],g[0]*a[1],g[1]*a[0],g[1]*a[1])
def basemults(n,m):
    k,l=n;p,s=m
    return (0,6*k*p+3*l*s-4*(k*s+l*p)),(8*k*p-4*l*s,4*(l*p-k*s))
def gmul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])

def calc(K):
    c={(k,l):coeff(k,l) for k in range(-9,10) for l in (-1,0,1) if coeff(k,l)!=(0,0)}
    reverse={T(n):n for n in c if T(n) in c}
    mother={n:(reverse[n],1) if n in reverse else (n,0) for n in c}
    need(len(reverse)==2 and len(set(n for n,_ in mother.values()))==30,'native orbit indices')
    fac=(3,-2); inv=(3,2);z=mul(fac,fac);den=256000000
    finite={};pools={};nextm={n:n for n in c};zero=(0,0,0,0)
    for d in range(K+1):
        for n in c:
            n0,en=mother[n]
            for m in c:
                m0,em=mother[m];D=d+em-en
                if D>=K:continue
                k,l=n;pp,ss=nextm[m];target=(k+pp,l+ss)
                if target==(0,0):continue
                W,G=basemults(n,m);g=gmul(c[n],c[m])
                w=mul(qpow(fac,d),plus(W,sc(-d,G)))
                val=mon(sc(1 if d==0 else 2,g),w)
                ix=rep(target);finite[ix]=cadd(finite.get(ix,zero),val)
        nextm={n:T(m) for n,m in nextm.items()}
    for n in c:
        n0,en=mother[n]
        for m in c:
            m0,em=mother[m];e=en-em;rshift=inv if e<0 else qpow(fac,e)
            W,G=basemults(n,m);g=sc(2,gmul(c[n],c[m]))
            a=mon(g,mul(rshift,plus(W,sc(-e,G))))
            b=mon(g,mul(rshift,sc(-1,G)))
            a0,b0=pools.get((n0,m0),(zero,zero))
            pools[n0,m0]=cadd(a0,a),cadd(b0,b)
    need(len(pools)==900,'all ordered native dual pairs')
    f=(Q(1,2),Q(3,8));need(mul(plus((1,0),sc(-1,z)),f)==(1,0),'sum geometric reciprocal')
    f2=mul(f,f);f3=mul(f,f2)
    S0=mul(qpow(z,K),f)
    S1=mul(qpow(z,K),plus(sc(K,f),mul(z,f2)))
    S2=mul(qpow(z,K),plus(plus(sc(K*K,f),sc(2*K,mul(z,f2))),mul(mul(z,plus((1,0),z)),f3)))
    ans=(0,0)
    for x in finite.values():ans=plus(ans,cinner(x,x))
    alltail=(0,0)
    for a,b in pools.values():
        term=plus(plus(mul(cinner(a,a),S0),sc(2,mul(cinner(a,b),S1))),mul(cinner(b,b),S2))
        alltail=plus(alltail,term)
    ans=plus(ans,alltail)
    return sc(Q(1,den**2),ans),sc(Q(1,den**2),alltail),len(finite)


def main():
    # Basic universal estimates for the separation theorem, BEFORE probing inputs.
    need((Q(2,5)-Q(14,5**4))>Q(37,100) and (14+Q(14,5**4))<15,'contracting projection cap')
    need(15/Q(37,100)<5**3,'orbit shift cap')
    need(14*(1+6**2)==518 and Q(518,5**8)<Q(1,518),'integer vector rigidity')
    need(Q(2,5)**2*5**15-Q(196,5**15)-324>196*(1+6**7)*(1+6),'no small-to-large collision')
    q,t,n=calc(15);q2,t2,n2=calc(18)
    need(q==q2,'independent shifted exact cutovers')
    S=10**100;u=isqrt(2*S*S);lo,hi=Q(u,S),Q(u+1,S)
    a,b=atan_bounds(Q(1,5),65);c,d=atan_bounds(Q(1,239),25);p0,p1=16*a-4*d,16*b-4*c
    vs=[(q[0]+q[1]*x)*p**4 for x in (lo,hi) for p in (p0,p1)]
    need(Q(592507346168761136204068481982385531,10**32)<min(vs)
         and max(vs)<Q(592507346168761136204068481982385532,10**32),'matches independent prior 64-separation enclosure')
    print(json.dumps(dict(status='PASS',bare_cos_coefficient_over_pi4=list(map(str,q)),
                          bare_cos_variance_45_digits=[fixed(min(vs),45),fixed(max(vs),45,True)],
                          cutovers_checked=[15,18],ordered_large_orbit_pools=900,
                          finite_nonzero_buckets_by_cutover=[n,n2],
                          infinitely_summed_tail_over_pi4_at_15=list(map(str,t)),
                          self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2,sort_keys=True))
if __name__=='__main__':main()
