#!/usr/bin/env python3
"""TRACE807 finite literal rare-clock spectral barrier arithmetic independently recertified.
The analytic barrier theorem and native Weyl/Egorov map remain exact source inputs."""
from fractions import Fraction as Q
from math import gcd
import json,argparse
p=41;A=Q(1151,1000);tau=Q(1,10**80)
def need(b,msg):
    if not b:raise ArithmeticError(msg)
def ln_pos(x,n=40):
    # ln x=2 atanh((x−1)/(x+1)), x>=1, positive rational terms.
    z=(Q(x)-1)/(Q(x)+1);need(0<=z<1,'log atanh range')
    r=2*sum((z**(2*j+1)/Q(2*j+1) for j in range(n)),Q(0))
    return r,r+2*z**(2*n+1)/(Q(2*n+1)*(1-z*z))
def addlog(a,b,k=1):return a[0]+k*b[0],a[1]+k*b[1]
ln2=ln_pos(2);ln5=addlog(ln_pos(Q(5,4)),ln2,2);ln41=addlog(ln_pos(Q(41,32)),ln2,5)
def atan_iv(b,n):
    terms=[Q((-1)**j,(2*j+1)*b**(2*j+1)) for j in range(n)]
    x=sum(terms);y=x+Q((-1)**n,(2*n+1)*b**(2*n+1));return min(x,y),max(x,y)
p5=atan_iv(5,45);p239=atan_iv(239,24);pi=16*p5[0]-4*p239[1],16*p5[1]-4*p239[0]
need(Q(3)<pi[0]<pi[1]<Q(22,7),'direct Machin bracket')
def rootlift(n):
    r=17;m=p
    while m<p**n:
        m=min(m*m,p**n);r=(r-(r*r-2)*pow(2*r,-1,m))%m
    need(r*r%p**n==2,'split root')
    return r
def counts(n):
    N=p**n;T=5*N//p;l=(3+2*rootlift(n))%N
    need(pow(l,T,N)==1 and pow(l,T//5,N)!=1 and (n==1 or pow(l,T//p,N)!=1),'exact full Cartan period')
    # Direct cycle decomposition by minimum unobserved residue.
    unseen=set(range(N));hist={};d=[0]*T
    while unseen:
        a=min(unseen);cycle=[];x=a
        while x in unseen:
            unseen.remove(x);cycle.append(x);x=l*x%N
        need(x==a,'closed permutation cycle')
        ell=len(cycle);hist[ell]=hist.get(ell,0)+1
        need(T%ell==0,'period divisor')
        for j in range(T):
            if j*ell%T==0:d[j]+=1
    expected=[8*sum(j%p**r==0 for r in range(n))+(j==0) for j in range(T)]
    need(d==expected and sum(d)==N,'full multiplicity formula')
    return hist
def floor(x):return x.numerator//x.denominator
def ceil(x):return -((-x.numerator)//x.denominator)
def out(x,upper=True,S=10**65):return str(Q((ceil if upper else floor)(Q(x)*S),S))
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bad-cap',action='store_true');ap.add_argument('--bad-profile',action='store_true');args=ap.parse_args()
    # Canonical squared tent exactly evaluated by integer weights at four actual clocks.
    W=sum(16*max(Q(0),1-4*abs(Q(5*k,p)-Q(3,2)))**2 for k in range(11,15))
    need(W==Q(16*2228,1681),'exact four rare clock weights')
    direct={n:counts(n) for n in (1,2)}
    rows=[]
    for n,eps,gamma,z0,v0 in [(31,Q(1,1600),Q(9,10),Q('0.99666'),Q('21.06')),(32,Q(1,200),Q(999,1000),Q('0.6592'),Q('9.21'))]:
        N=p**n;T=5*N//p;s=tau*N
        lnT=addlog(ln5,ln41,n-1)
        need(lnT[1]<(116 if n==31 else 121),'registered log bounds')
        H=(1/eps+2*(1+lnT[1])/(1-eps))/3
        need(H<(612 if n==31 else 149),'registered cotangent estimate')
        rem=(A*s)**3*T/(3*eps)
        need(rem<1-gamma and A*s/2<Q(1,4),'uniform Cayley cubic and tan analytic domain')
        b=s*s*A*A*N*H*H/(4*gamma*gamma)
        need(b<(Q(15,10**6) if n==31 else Q(1,20)),'registered bad barrier fraction')
        # Center mass bound: nested divisibility counts; sum of capped number in every layer.
        K=min(T,ceil(2*b*T));need(0<=K<=T,'integer center cap')
        lost=Q(8*sum(min(K,T//p**r) for r in range(n))+(K>0),N)
        need(sum(8*T//p**r for r in range(n))+1==N,'exact full rank profile normalization')
        # Dropping rank mass from the bad centers would not be justified; retain all nested caps.
        if args.bad_profile and n==32:need(K==0,'negative bad-set deletion')
        # Independent pi bound instead of looser 2pi k<88.
        real=1-(28*pi[1]*eps)**2/2-2*lost
        need(real>z0,'strict real phase-unwound lower bound')
        lower=W*real*real
        if args.bad_cap and n==32:v0=Q('21.06')
        need(lower>v0,'registered canonical lower bound')
        rows.append({'n':n,'lnT_upper':out(lnT[1]),'cotangent_upper':out(H),'Cayley_remainder_upper':out(rem),'bad_barrier_fraction_upper':out(b),'bad_center_integer_upper':K,'lost_mass_upper':out(lost),'trace_real_lower':out(real,False),'canonical_lower':out(lower,False)})
    print(json.dumps(dict(scope='finite exact numerical Cayley spectral barrier bounds at literal 41^31 and 41^32; analytic barrier theorem and native map hypotheses retained; no asymptotic',direct_orbit_histogram=direct,rows=rows),sort_keys=True))
if __name__=='__main__':main()
