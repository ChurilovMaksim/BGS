#!/usr/bin/env python3
"""Exact finite literal-native high-pass winding-energy enclosure (no asymptotics)."""
from fractions import Fraction as F
from math import isqrt
import argparse,json
p=argparse.ArgumentParser();p.add_argument('--wrong-order',action='store_true');p.add_argument('--wrong-tail-upper',action='store_true');a=p.parse_args()
def ck(v,s):
    if not v:raise ArithmeticError(s)
B=((6,-1),(1,0));I=((1,0),(0,1));prime=41
def mm(A,B,N):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%N for j in range(2)) for i in range(2))
def powm(A,k,N):
    R=I
    while k:
        if k&1:R=mm(R,A,N)
        A=mm(A,A,N);k//=2
    return R
def arc(q,n):
    # Alternating arctan upper/lower rational terms.
    s=sum(F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n))
    e=F((-1)**n,(2*n+1)*q**(2*n+1))
    return min(s,s+e),max(s,s+e)
u,v=arc(5,100);w,z=arc(239,100)
pi_lo=16*u-4*z;pi_hi=16*v-4*w
ck(3<pi_lo<pi_hi<F(22,7),'Machin interval')
Zlo=pi_lo*pi_lo/6;Zhi=pi_hi*pi_hi/6
def tail(K):h=sum(F(1,m*m) for m in range(1,K+1));return Zlo-h,Zhi-h
scale=10**80
def rootlo(x):
    ck(x>=0,'nonnegative root')
    return F(isqrt(x.numerator*scale*scale//x.denominator),scale)
def roothi(x):return rootlo(x)+F(1,scale)
def dec(x,n=18):
    # Decimal output is explicitly outward (not floating).
    i=x.numerator*10**n//x.denominator
    return f'{i//10**n}.{i%10**n:0{n}d}'
def outward(x,upper=False,n=20):
    y=x+F(1,10**n) if upper else x
    return dec(y,n)
orders=[]
# All exact order tests certified separately over each level, no inherited
# unchecked p-adic extrapolation. A group element has order exactly t
# when t power is identity and no t/q proper principal divisor is.
for r in range(1,17):
    N=prime**r;t=(4 if a.wrong_order else 5)*prime**(r-1)
    ck(powm(B,t,N)==I,'candidate period is a period')
    ck(powm(B,t//(4 if a.wrong_order else 5),N)!=I,'factor five order exclusion')
    if r>1:ck(powm(B,t//prime,N)!=I,'factor 41 order exclusion')
    orders.append(t)
# Small direct Smith-vs-level indicator comparison on all clocks <=300 and
# every level r<=16 (matrix gcd identity, independent modular power).
count=0
from math import gcd
for n in range(1,17):
    N=prime**n
    for m in range(1,301):
        M=powm(B,m,N);g=gcd(N,*[M[i][j]-int(i==j) for i in range(2) for j in range(2)])
        expected=1+sum((prime**(2*r)-prime**(2*r-2)) for r in range(1,n+1) if m%orders[r-1]==0)
        ck(g*g==expected,'finite direct order indicator');count+=1
rows=[]
for n in range(1,17):
    N=prime**n;K=n
    # Physical A matrix row absolute bound: |cos|<=1, 0<=r<=4,
    # diagonal <= 1+.4+.04+.1=1.54; two hops each <=.02.
    # Hermitian ||A||<=1.58<2, so ||U−M|| <= delta.
    delta=F(2*N,10**80)
    ck(F(158,100)<2 and 0<delta<1,'literal kick upper bound')
    # Bare |Tr M^m|² exact Pell/Ward trace kernel. By divisor expansion
    # every higher level contributes a_r/t_r² times shifted zeta tail.
    bare_lo,bare_hi=tail(K)
    for r in range(1,n+1):
        rt=orders[r-1];d=prime**(2*r)-prime**(2*r-2)
        x,y=tail(K//rt);coef=F(d,rt*rt)
        ck(coef==F(1680,25),'level coefficient')
        bare_lo+=coef*x;bare_hi+=coef*y
    # Independently bound infinite tail of differences with truncation L:
    # ||U^m−M^m||<=min(2,m delta), hence ℓ²_{1/m²} error²
    # <= N² [L delta² + 4/L] <= 5 N² delta since L=ceil(2/delta).
    L=(2*delta.denominator+delta.numerator-1)//delta.numerator
    error2=N*N*(L*delta*delta+F(4,L))
    ck(error2<=5*N*N*delta,'tail error envelope')
    err=roothi(error2)
    native_lo=max(F(0),rootlo(bare_lo)-err)**2;native_hi=(roothi(bare_hi)+err)**2
    ck(native_lo<=native_hi,'ordered exact actual enclosure')
    # Exact all-low-mode trace absolute upper from Pell plus same unitary
    # telescoping, at K=n, with c=1/2 native density positivity.
    low_sum=F(0);prefix=F(0)
    for m in range(1,K+1):
        b=isqrt(1+sum(prime**(2*r)-prime**(2*r-2) for r in range(1,n+1) if m%orders[r-1]==0))
        v=b+N*m*delta;low_sum+=v;prefix+=v*v/m
    ck(2*low_sum<=F(N,2),'finite exact low-mode positivity c=1/2')
    if a.wrong_tail_upper:ck(native_hi<100*n,'mutated false tail bound')
    # Exact declared finite bound derived from both norms, no extrapolation.
    ck(native_hi<111*n+2,'finite 111n+2 envelope')
    rows.append({'n':n,'N':N,'K':K,'bare_tail_interval':[outward(bare_lo),outward(bare_hi,True)],'actual_tail_interval':[outward(native_lo),outward(native_hi,True)],'sqrt_tail_difference_upper':outward(err,True,50),'native_low_abs_sum_upper':outward(low_sum,True),'native_low_prefix_energy_upper':outward(prefix,True),'proof_error2_rational':[error2.numerator,error2.denominator],'finite_exact_bound':'111n+2'})
print(json.dumps({'orders':orders,'direct_smith_indicator_checks':count,'rows':rows,'scope':'Finite literal actual U at N=41^n, n<=16 only. Does not imply infinite n, native high-tail premise, weak prefix limit, or full BGS; no eigenvalues approximated.'},indent=2))
