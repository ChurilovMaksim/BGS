#!/usr/bin/env python3
"""Exact symmetric-midpoint 7-adic phase gap, finite grid and Gauss noncancellation controls.
No physical chronological return or asymptotic proof is claimed."""
import argparse, json
from fractions import Fraction as Q
from collections import Counter
from math import gcd
P=7
def need(x,msg):
    if not x: raise ArithmeticError(msg)
def vp(x):
    need(x!=0,'zero has no finite valuation')
    k=0
    while x%P==0:k+=1;x//=P
    return k
def root(v,n,seed):
    need((seed*seed-v)%P==0 and seed%P!=0,'bad root seed')
    # Hensel via quadratic convergence, precision doubles.
    r=seed; k=1
    while k<n:
        k=min(2*k,n);m=P**k
        r=(r-(r*r-v)*pow(2*r,-1,m))%m
    need((r*r-v)%P**n==0 and r%P==seed,'lift')
    return r
def divp(num,den,m):
    t=vp(den)
    need(num%(P**t)==0,'nonintegral rational')
    return (num//P**t)*pow(den//P**t,-1,m)%m
def midpoint_gap(a,b,delta,n):
    # integral of b*(y²-delta²/4)/(y²-a²/4) on [-delta/2,delta/2].
    # Raw summand 2*b*delta^(2j+3)/[a^(2j+2)*(2j+1)*(2j+3)].
    m=P**n; ans=0
    h=vp(delta)
    for j in range(n):
        den=(2*j+1)*(2*j+3);v=vp(den)
        need((2*j+3)*h>=v,'admissible term')
        M=m*P**v
        numerator=2*b*pow(delta,2*j+3,M)*pow(pow(a,2*j+2,M),-1,M)%M
        ans=(ans+divp(numerator,den,m))%m
    # v7((2j+1)(2j+3))<j for j>=1: for j=1,2 obvious by direct check;
    # j>=3, at most one divisible by 7 and 7^j>2j+3 (induction).
    # All omitted j>=n terms have valuation >= (2j+3)h-(j-1)>n.
    need(all(vp((2*j+1)*(2*j+3))<j for j in range(1,n+1)),'tail check')
    return ans
def log_gap(a,b,c,delta,n):
    # Independent logarithm via symmetric ratio: ratio=(a+delta)^2/(a-delta)^2
    # log ratio = 4*sum_{j>=0} (delta/a)^(2j+1)/(2j+1)
    # Actual ratio (r+ +a)*r-/(r+*(r-+a)) = ((a+delta)/(a-delta))².
    m=P**n; ans=b*delta
    for j in range(n+1):
        den=2*j+1;v=vp(den);M=m*P**v
        num=4*c*pow(delta,den,M)*pow(pow(a,den,M),-1,M)%M
        ans=(ans+divp(num,den,m))%m
    return ans%m
def data(n,h,q,z,u):
    M=P**n;d=root(2,n,3);a=d*q%M;b=q*pow(2,-1,M)%M
    c=((P**(2*h)*z*z-2*q*q)*pow(8*d,-1,M)+P**(2*h+1)*u)%M
    disc=(2*q*q+8*d*c)%M
    need(vp(disc)==2*h and c%7==4,'native residue or discriminant')
    delta=P**h*root(disc//P**(2*h),n-2*h,z%7)
    rm=(-a-delta)*pow(2,-1,M)%M;rp=(-a+delta)*pow(2,-1,M)%M
    need(all((b*x*(x+a)-c*a)%M==0 and x%7 and (x+a)%7 for x in (rm,rp)),'stationary root')
    return a,b,c,delta
def reduce_cyclotomic(counter,m):
    # For p^n, delete exponent block last coefficient with exact Phi_{p^n}.
    stride=m//P; out=[]
    for r in sorted({r%stride for r in counter}):
        v=[counter.get(r+j*stride,0) for j in range(P)]
        out.extend((r+j*stride,v[j]-v[-1]) for j in range(P-1) if v[j]!=v[-1])
    return out
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bad-valuation',action='store_true');ap.add_argument('--bad-grid-step',action='store_true');a=ap.parse_args()
    depth_cases=grid_cases=gauss_cases=0; grids=[]
    for h in range(1,9):
        for n in (6*h+3,6*h+4):
            for q in (1,8,6):
                for z in (1,2,3,8,12,100):
                    aa,b,c,d=data(n,h,q,z,0);g=midpoint_gap(aa,b,d,n)
                    need(g==log_gap(aa,b,c,d,n),'midpoint vs logarithm')
                    need(vp(g)==3*h+int(a.bad_valuation),'phase valuation')
                    lead=2*b*pow(d,3,P**n)*pow(3*aa*aa,-1,P**n)%P**n
                    need((g-lead)%P**(3*h+1)==0,'leading coefficient')
                    # Equal Gauss magnitudes imply relative ±1; exact cyclotomic
                    # numerator of 1±e_N(g) not zero.
                    for s in (-1,1):
                        need(reduce_cyclotomic(Counter({0:1,g:s}),P**n),'noncancellation')
                        gauss_cases+=1
                    depth_cases+=1
    # Independently verify concrete finite grids by sorted residues and successive local slopes;
    # include all representative unit-square root seeds, three q families.
    for h in range(1,5):
        for k in (1,2,3):
            n=3*h+1+k; M=P**n; step=P**(3*h+1+int(a.bad_grid_step))
            for q in (1,8,6):
                for z in (1,2,3):
                    vals=[]
                    for u in range(P**k):
                        aa,b,c,d=data(n,h,q,z,u);g=midpoint_gap(aa,b,d,n)
                        need(vp(g)==3*h,'grid phase valuation')
                        need(g==log_gap(aa,b,c,d,n),'grid midpoint vs logarithm')
                        vals.append(g)
                    need(all((g-vals[0])%step==0 for g in vals),'grid step')
                    normalized=[(g-vals[0])//step % P**k for g in vals]
                    need(sorted(normalized)==list(range(P**k)),'grid not permutation')
                    # Every slope residue across successive u has one fixed nonzero value.
                    slope=(normalized[1]-normalized[0])%P
                    aa,_,_,d=data(n,h,q,z,0)
                    need(slope==4*(d//P**h)*pow(aa,-1,P)%P,'explicit stationary derivative slope')
                    need(slope!=0 and all((y-x)%P==slope for x,y in zip(normalized,normalized[1:])),'grid first derivative')
                    grids.append([h,k,q,z,slope,len(normalized)])
                    grid_cases+=len(vals)
    # Exact Gauss sums in small prime powers: relative coefficient sign and magnitude via
    # autocorrelation of quadratic residues, no numerical complex arithmetic.
    gchecks=0
    for n in (1,2,3):
        M=P**n; ref=Counter(x*x%M for x in range(M)); refred=reduce_cyclotomic(ref,M)
        for u in range(1,P):
            G=Counter(u*x*x%M for x in range(M)); s=-1 if n%2 and pow(u,3,P)==P-1 else 1
            need(reduce_cyclotomic(G,M)==[(r,s*v) for r,v in refred],'Gauss relative sign')
            # |G|²=M in ring, equivalent to all phase differences.
            A=Counter((x-y)%M for x,cx in G.items() for y,cy in G.items() for _ in range(cx*cy))
            need(reduce_cyclotomic(A,M)==[(0,M)],'Gauss magnitude')
            gchecks+=1
    # Independent discriminant density via valuation and Euler's criterion, not enumeration of squares.
    density=[]
    for n in range(2,7):
        M=P**n;d=root(2,n,3); hit=Counter()
        for c in range(4,M,P):
            active=[]
            for q in (1,8,6):
                discr=(2*q*q+8*d*c)%M
                if not discr: active.append(q);continue
                valuation=vp(discr)
                if valuation%2==0 and pow(discr//P**valuation,3,P)==1:active.append(q)
            need(len(active)<=1,'discriminant disjointness')
            hit.update(active)
        # Divide out valuation directly: each even v contributes 3*7^(r-v-1), plus 0.
        r=n-2
        expected=1+sum(3*P**(r-v-1) for v in range(0,r,2))
        need(all(hit[q]==expected for q in (1,8,6)),'exact per-q density')
        density.append([n,expected,P**(n-1),str(Q(3*expected,P**(n-1)))])
    need(Q(6,49)*(1-Q(3,7)*Q(7,16))==Q(39,392),'limiting atom weight')
    need(Q(6,49)*Q(3,7)*Q(7,16)==Q(9,392),'limiting active weight arithmetic')
    print(json.dumps(dict(scope='finite exact midpoint stationary gap, phase grids and independent Gauss controls only; native source chart assumptions retained',depth_cases=depth_cases,noncancel_cyclotomic_pairs=gauss_cases,grid_cases=grid_cases,grid_cylinders=len(grids),gauss_magnitude_sign_checks=gchecks,discriminant_census=density,slopes=grids),sort_keys=True))
if __name__=='__main__': main()
