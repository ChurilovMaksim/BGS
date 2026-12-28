#!/usr/bin/env python3
"""TRACE809 exact independent rational arithmetic of finite merger and once-counted pairable budgets.
Analytic norm/word estimates are imported from the paper, not proved by this arithmetic."""
from fractions import Fraction as Q
from math import isqrt, factorial
from collections import defaultdict
import json,argparse
def need(c,msg):
    if not c:raise ArithmeticError(msg)
p=41;N=p**33;T=5*p**32;L=5*p**21;P=p**11;s=Q(N,10**80);a=Q(1151,1000);m=14*T
def sqrt_upper(x):
    x=Q(x);D=10**70
    n=isqrt(x.numerator*D*D//x.denominator)
    if Q(n*n,D*D)==x:return Q(n,D)
    lo,hi=Q(n,D),Q(n+1,D)
    need(lo*lo<x<hi*hi,'strict sqrt bracket')
    return hi
def exp_pos(x):
    x=Q(x);need(0<=x<25,'positive finite exp argument')
    n=96;z=Q(1);term=Q(1)
    for j in range(1,n+1):term*=x/j;z+=term
    nextterm=term*x/(n+1)
    return z,z+nextterm/(1-x/(n+2))
def exp_negative(x):
    l,h=exp_pos(x);return 1/h,1/l
def compact(x):
    # Compact outward upper endpoint; exact Fraction decisions precede serialization.
    D=10**85;x=Q(x);return str(Q(-((-x.numerator*D)//x.denominator),D))
def lower(x):
    D=10**45;x=Q(x);return str(Q(x.numerator*D//x.denominator,D))
# Compute native coefficient sigma directly; independent dictionary group by signed invariant and mod41 port classes.
r={0:4,1:2,-1:2,6:-1,-6:-1,7:-2,-7:-2,8:-1,-8:-1}
marks=[]
for l in (-1,0,1):
    for b in range(-9,10):
        v=r.get(b,0)
        x=2000*(abs(b)==7)+100*v-400*(b==0) if l==0 else -3*v
        y=5*(r.get(b+1,0)-r.get(b-1,0)) if l==0 else -4*l*v
        if x or y:marks.append((l,b,x,y))
need(len(marks)==32,'32 marks')
sigma=sum(Q(x*x+y*y,4000**2) for l,b,x,y in marks);need(sigma==Q(66033,160000),'sigma')
H=tuple(pow(37,j,p) for j in range(5))
lookup=defaultdict(list)
for l,b,x,y in marks:
    norm=l*l-2*b*b;coord=(l+17*b)%p
    need(norm%p!=0 and coord and x*x+y*y<2000**2,'unit native mark and coefficient')
    lookup[norm,min(coord*h%p for h in H)].append((l,b,x,y))
alias=defaultdict(list)
for l,b,x,y in marks:
    norm=l*l-2*b*b;co=(l+17*b)%p
    opp=min((-co*h)%p for h in H)
    for ll,bb,xx,yy in lookup[norm,opp]:
        if (ll,bb)==(-l,-b):continue
        jj=next(j for j,h in enumerate(H) if ((ll+17*bb)*h+co)%p==0)
        need(jj in (1,4),'alias ±1')
        alias[jj].append((x*xx-y*yy,x*yy+y*xx))
need(set(alias)=={1,4} and all(sorted(v)==[(-28,-96),(-28,96)] for v in alias.values()),'directed inverse aliases')
# Each native lag's aggregate covariance is derived from the exact coefficient products.
lag={j:sum((Q(v[0],4000**2) for v in z),Q(0)) for j,z in alias.items()}
need(all(x==-Q(7,2*10**6) for x in lag.values()),'lag covariance')
# Exact coarsening guard evaluated from analytic node powers / c0,c1 / Abel formula.
def coarsening(e,h):
    l=5*p**(e-1);q=p**(33-e)
    v=a*s*sqrt_upper(l);b=a*s*l;Q0=30*v*v;b2=v+5*v*v
    full_pair=21+Q(270*27*l,p**27)+6*sqrt_upper(p**27)/l
    need(full_pair<25,'full block collision constant')
    merge=Q(m,l)*(Q(21,10)*(6*v*Q0+9*Q0**2+6*b*Q0**2+2*sqrt_upper(N)*Q0**3)+12*v*Q0+3*Q0**2)
    c0=Q(2);c1=2*(1+Q((e-1)*p,5))
    for rr in range(34-e,e):
        u=min(rr,33-rr);w=max(rr,33-rr)
        c0+=Q(p**(2*e-33),l)
        c1+=p**(e-w)*Q(p,5)*(Q(p,p-1)+e-1-u)
    degenerate=m*s*s/40000
    abel=a*a*s*s*(m+h*l)*sqrt_upper(c0+c1*Q(h,q))*(sqrt_upper(Q(1,h))+Q(4,3)*b2*sqrt_upper(h))
    duhamel=5*a*a*m*s*s*b2
    return merge,degenerate,abel,duhamel
def laguerre(n,x):
    if not n:return Q(1)
    u,v=Q(1),2-x
    for j in range(2,n+1):u,v=v,((2*j-x)*v-j*u)/j
    return v
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bad-cap',action='store_true');ap.add_argument('--bad-moment',action='store_true');args=ap.parse_args()
    need(Q(21)+Q(270*23*5,41)+114<900,'all-block collision constant')
    need(exp_pos(Q('3.73'))[0]>41 and exp_pos(Q('1.64'))[0]>5 and Q(2)+Q('1.64')+32*Q('3.73')<=123,'rigorous Fourier interval l1 log bound')
    checks=[]
    for e,h,limit in [(19,534000000000,Q('0.000024')),(20,83370000000,Q('0.000031')),(21,11600000000,Q('0.000047')),(22,286000000,Q('0.00023')),(23,2740000,Q('0.0087'))]:
        terms=coarsening(e,h);total=sum(terms)
        need(total<(Q('0.0001') if args.bad_cap and e==22 else limit),'chronological transfer cap')
        checks.append({'e':e,'h':h,'terms_upper':[compact(x) for x in terms],'total_upper':compact(total),'threshold':str(limit)})
    # With exact sigma and exact covariance, use true A (not the verifier's slack 2.284).
    k=14;kap=s*s*T*(sigma+sum(lag.values())*(1-Q(1,L)))
    A=s*s*T*k*k*(sigma+Q(1,40000))/2;need(A<Q('2.284'),'pairable envelope');_,eA=exp_pos(A);need(eA<10,'exp envelope')
    G=Q(246,5*p**5);edge=s*s*T*k*k/(80000*L)
    cross=(G*(4*A*A+A)+Q(2,5*p**5)*A*A)*eA
    correction_edge=2*edge*eA
    repeat=(k*s)**2*A*eA/2
    # covariance error upper via inverse sqrt exact rational denominator lower.
    x=kap/P; sq=sqrt_upper(x);lo=sq-Q(1,10**70);need(lo>0 and lo*lo<x,'covariance lower sqrt')
    covariance=4*k*P*abs(lag[1])*s*s/lo
    _,egrowth=exp_pos(189*kap);euler=35000*kap*kap*egrowth/P
    need(cross<Q('0.000098493') and correction_edge<Q('1e-36') and repeat<Q('1e-49') and covariance<Q('1.5e-30') and euler<Q('3e-15'),'pairable component bounds')
    total=cross+correction_edge+repeat+covariance+euler;need(total<Q('0.0001'),'entire pairable bound')
    combined=sum(coarsening(22,286000000))+total;need(combined<Q('0.00033'),'combined finite literal trace remainder budget')
    brackets=[('0.11795831305','0.11795831306'),('0.03844896248','0.03844896249'),('-0.02657831843','-0.02657831842'),('-0.07597852542','-0.07597852541')]
    centers=[]
    for k,(lo,hi) in zip(range(11,15),brackets):
        x=k*kap;pol=laguerre(k-1,x)/k;el,eh=exp_negative(x/2);a,b=sorted([pol*el,pol*eh])
        if args.bad_moment and k==13:lo,hi='0.02657831842','0.02657831843'
        need(Q(lo)<a<=b<Q(hi),'Laguerre signed moment')
        centers.append({'k':k,'bounds':[lower(a),compact(b)]})
    print(json.dumps(dict(scope='finite literal TRACE809 numerical envelopes only with analytic chronological, matching, and covariance estimates retained; entire nonpairable Rk open',coarsening=checks,kappa=str(kap),pairable_upper=compact(total),combined_upper=compact(combined),pairable_components_upper=dict(cross=compact(cross),edge=compact(correction_edge),repeat=compact(repeat),covariance=compact(covariance),Euler=compact(euler)),center_intervals=centers,native_aliases={str(k):v for k,v in alias.items()}),sort_keys=True))
if __name__=='__main__':main()
