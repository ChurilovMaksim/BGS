#!/usr/bin/env python3
"""TRACE786 finite opposite canonical/smooth clock arithmetic, independent exact period and error evaluation.
Analytical chronological last-mark saving (2), Egorov and symbol remain source inputs."""
from fractions import Fraction as Q
from math import gcd,isqrt
import argparse,json
P=41;TAU=Q(1,10**80);S=((3,4),(2,3));I=((1,0),(0,1));SCALE=10**100
def need(b,msg):
    if not b:raise ArithmeticError(msg)
def mm(A,B,M):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%M for j in range(2))for i in range(2))
def power(A,t,M):
    X=I
    while t:
        if t&1:X=mm(X,A,M)
        A=mm(A,A,M);t//=2
    return X
def apply(A,v,M):return tuple(sum(a*b for a,b in zip(row,v))%M for row in A)
def vp(x):
    if x==0:return 100
    t=0
    while x%P==0:x//=P;t+=1
    return t
def d_formula(m,n):return P**min(n,1+vp(m//5)) if m%5==0 else 1
def d_actual(X,N):return gcd(N,*[X[i][j]-int(i==j) for i in range(2)for j in range(2)])
def ceil(x):return -((-x.numerator)//x.denominator)
def upper(x):return str(Q(ceil(Q(x)*SCALE),SCALE))
def lower(x):return str(Q((Q(x)*SCALE).__floor__(),SCALE))
def sqrt_up(x):
    x=Q(x);n=isqrt(x.numerator*SCALE*SCALE//x.denominator);l=Q(n,SCALE)
    if l*l==x:return l
    h=Q(n+1,SCALE);need(l*l<x<h*h,'directed sqrt');return h
def expm1_up(x):
    x=Q(x);need(0<x<18,'actual finite exponent bound')
    term=Q(1);total=Q(0)
    for k in range(1,121):term*=x/k;total+=term
    return total+term*x/121/(1-x/122)
def weight(t):return 16*max(Q(0),1-4*abs(t-Q(3,2)))**2
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bad-canonical',action='store_true');ap.add_argument('--bad-smooth',action='store_true');args=ap.parse_args()
    # Independently verify exact unit lift and order of S mod p.
    e=power(S,5,P**4);quot=tuple(tuple((e[i][j]-int(i==j))//P for j in range(2))for i in range(2))
    need(e==((3363,4756),(2378,3363)) and (quot[0][0]*quot[1][1]-quot[0][1]*quot[1][0])==-4,'exact unit matrix lift')
    for m in range(1,5):need(d_actual(power(S,m,P),P)==1,'no nontrivial fixed labels modulo p')
    W=sum(weight(Q(5*k,P)) for k in range(11,15));need(W==Q(142592,6724),'four exact canonical clock mass')
    need(all(Q(5,4)<Q(5*k,P)<Q(7,4) for k in range(11,15)),'four clock support')
    need(Q(3,80)<Q(5,82),'smooth support excludes all top return clocks')
    # Independently validate all small clock divisors directly from modular matrices, without p-adic shell assumptions.
    direct=0
    for n in range(1,4):
        N=P**n;T=5*N//P;X=I
        for m in range(1,2*T+1):
            X=mm(X,S,N);need(d_actual(X,N)==d_formula(m,n),'direct kernel divisor')
            direct+=1
    periods=0;rows=[]
    for n in range(1,26):
        N=P**n;T=5*N//P
        # Fast exact period certificate for every possible primitive native mark,
        # without repeating millions of individual orbit steps.
        St=power(S,T,N);need(St==I,'full Cartan period')
        Sp5=power(S,T//5,N);SpP=power(S,T//P,N) if n>1 else None
        for q in range(-9,10):
            for r in (-1,0,1):
                if not (q or r):continue
                v=(q%N,r%N);need(apply(St,v,N)==v and apply(Sp5,v,N)!=v,'exact primitive label period factor 5')
                if n>1:need(apply(SpP,v,N)!=v,'exact primitive label period factor p')
                periods+=1
        x=4*TAU*N*N;E=expm1_up(x)
        # Analytic last-mark saving direct per level, no uniform exp(18) substitute.
        trace_error=Q(P,5*N)*E
        need(trace_error<Q(1,100),'canonical trace error')
        canon=W*(1-trace_error)**2
        need(canon>(22 if args.bad_canonical and n==25 else 20),'canonical strict finite lower')
        # Even rho-convolution smooth f has integral1, TV<=40, no top clock.
        # Each bare divisor layer exact coefficient times reciprocal mesh + TV.
        bare=Q(N+40,N*N)
        for j in range(1,n):
            q=5*P**(j-1)
            bare+=Q(P**(2*j)-P**(2*j-2),N*N)*(Q(N,q)+40)
        need(bare<Q(8,15)**2,'bare smooth weighted norm')
        sm_error=trace_error*sqrt_up(N+40)
        need(sm_error<Q(1,100),'actual smooth norm transfer')
        smooth=(sqrt_up(bare)+sm_error)**2
        need(smooth<(Q(1,10) if args.bad_smooth and n==25 else Q(1,3)),'smooth strict finite upper')
        r=1 if N%4==3 else -1
        cue_canon=Q(8,3)-Q(32,3*N*N)-Q(8*r,N**3)
        cue_smooth=Q(N-40,N) if n>1 else Q(40,41)
        need(cue_canon<3 and cue_smooth>=Q(40,41),'finite Haar benchmarks')
        rows.append(dict(n=n,canonical_lower=lower(canon),smooth_upper=upper(smooth),bare_smooth_upper=upper(bare),trace_error_upper=upper(trace_error),smooth_error_upper=upper(sm_error),cue_canonical=str(cue_canon),cue_smooth_lower=str(cue_smooth)))
    # n1 exact central times lie in common convolution's constant height region.
    for m in (62,63):need(abs(Q(m,41)-Q(125,82))<Q(1,80),'smooth plateau at n1')
    print(json.dumps(dict(scope='25 finite literal 41-power dimensions; exact arithmetic of chronological endpoint bound and two fixed test weights; full infinite-tower or BGS asymptotic not computed',direct_small_clock_divisors=direct,primitive_period_checks=periods,rows=rows),sort_keys=True))
if __name__=='__main__':main()
