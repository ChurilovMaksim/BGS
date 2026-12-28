#!/usr/bin/env python3
"""TRACE672 finite 7-power full-band arithmetic: independent symmetric square sums,
early exp enclosure and all dyadic cell maxima in exact closed form. No asymptotic claim."""
from fractions import Fraction as Q
from math import isqrt
import json,argparse
P=7;A=Q(1151,1000);B=Q(685,1000);TAU=Q(1,10**80);S=10**85
def need(x,msg):
    if not x:raise ArithmeticError(msg)
def ceil(x):return -((-x.numerator)//x.denominator)
def floor(x):return x.numerator//x.denominator
def up(x):return Q(ceil(Q(x)*S),S)
def down(x):return Q(floor(Q(x)*S),S)
def sqrt_up(x):
    x=Q(x);need(x>=0,'nonnegative sqrt')
    z=isqrt(x.numerator*S*S//x.denominator)
    lo,hi=Q(z,S),Q(z+1,S)
    if lo*lo==x:return lo
    need(lo*lo<x<hi*hi,'outward sqrt')
    return hi
def exp_up(x):
    # Range-reduce to [0,1], bound Taylor with positive geometric tail, round upward
    # before each squaring. Independent of source crude exp(55) estimate.
    x=Q(x);need(0<=x<55,'early exponential bound')
    z=x/64;v=term=Q(1)
    for j in range(1,96):term*=z/j;v+=term
    E=up(v+term*z/96/(1-z/97))
    for _ in range(6):E=up(E*E)
    return E
def progression_sq(first,step,count):
    if count<=0:return Q(0)
    return count*first*first + first*step*count*(count-1) + step*step*count*(count-1)*(2*count-1)/6
def Bsum(N,q):
    # Reflection m -> 3N-m is a bijection of q-multiples in the support
    # because q|3N; no central clock for odd N.
    need((3*N)%q==0 and N%2 and q%2,'symmetric mesh')
    lo=ceil(Q(5*N,4*q));hi=floor(Q(3*N,2*q));c=max(0,hi-lo+1)
    return 2*progression_sq(Q(4*q*lo-5*N),Q(4*q),c)
def weight(m,N):return 16*max(Q(0),1-4*abs(Q(m,N)-Q(3,2)))**2
def direct(N,q):
    return sum(min(4*m-5*N,7*N-4*m)**2 for m in range(ceil(Q(5*N,4)),floor(Q(7*N,4))+1) if m%q==0)
def exact_bare_and_cue(n):
    N=P**n;bn=Bsum(N,1)
    # Use disjoint exact valuation shells B(T_r)-B(T_(r+1)), not telescoping difference of d².
    weighted=bn-Bsum(N,3)
    for r in range(1,n+1):
        qr=3*P**(r-1)
        shell=Bsum(N,qr)-(Bsum(N,qr*P) if r<n else 0)
        weighted+=P**(2*r)*shell
    bare=16*weighted/N**4;cue=16*bn/N**3
    # independent odd mesh closed form
    sign=1 if N%4==3 else -1
    need(cue==Q(8,3)-Q(32,3*N*N)-Q(8*sign,N**3),'odd finite CUE exact formula')
    return bare,cue
def exact_max_weight_sum(u,M,L,N,n):
    """Sum max weight times R(cell length) over *all* right cells by arithmetic progression,
    without looping over exponential cell count. Last partial cell handled separately."""
    if M<=L:return Q(0),0
    count=(M-1-L)//(2*L)+1
    full=(M//(2*L));partial=count-full
    need(partial in (0,1) and full<=count,'right cells count')
    def R(J):return 1+Q((2*n+1)*(J-1),N)
    center=Q(3*N,2)
    # Full cell starts a_k=u+L+2Lk, ends b_k=u+2L-1+2Lk.
    # On left use b_k, on right a_k, and at most one straddling cell contributes 16.
    a0=u+L;b0=u+2*L-1; step=2*L
    left=min(full,max(0,floor((center-b0)/step)+1))
    right0=min(full,max(left,ceil((center-a0)/step)))
    # Left max weight = 16*(4 b_k−5N)^2/N², right = 16*(7N−4 a_k)^2/N².
    s=progression_sq(Q(4*b0-5*N),Q(4*step),left)
    s+=progression_sq(Q(7*N-4*(a0+step*right0)),Q(-4*step),full-right0)
    crossing=right0-left
    need(crossing in (0,1),'at most one central straddler')
    s+=crossing*N*N
    ans=16*s/N**2*R(L)
    if partial:
        lo=u+(2*full+1)*L;hi=u+M-1
        need(lo<=hi and hi-lo+1<L,'last partial right cell')
        point=min(Q(hi),max(Q(lo),center))
        ans+=weight(point,N)*R(hi-lo+1)
    return ans,count
def small_controls():
    checks=0;cells=0
    for N in (7,21,49,343):
        for q in (1,3,21,147):
            if (3*N)%q:continue
            need(Bsum(N,q)==direct(N,q),'direct symmetric square sums')
            checks+=1
    for n in (1,2,3,4):
        N=P**n;u=ceil(Q(5*N,4));M=floor(Q(7*N,4))-u+1
        D=1<<(M-1).bit_length()
        for j in range(D.bit_length()-1):
            ell=1<<j
            W,c=exact_max_weight_sum(u,M,ell,N,n)
            Wdirect=Q(0)
            for k in range(c):
                lo=u+(2*k+1)*ell;hi=min(u+(2*k+2)*ell-1,u+M-1)
                point=min(Q(hi),max(Q(lo),Q(3*N,2)))
                Wdirect+=weight(point,N)*(1+Q((2*n+1)*(hi-lo),N))
            need(W==Wdirect,'exact all cell maxima formula');cells+=c
    # Independent actual bare powers using full 2x2 modular matrices for n<=4.
    powers=0
    for n in range(1,5):
        N=P**n;L=((3,-4),(-2,3));X=((1,0),(0,1))
        from math import gcd
        val=Q(0)
        for m in range(1,floor(Q(7*N,4))+1):
            X=tuple(tuple(sum(X[i][k]*L[k][j] for k in range(2))%N for j in range(2)) for i in range(2))
            d=gcd(N,*[X[i][j]-int(i==j) for i in range(2) for j in range(2)])
            val+=weight(m,N)*Q(d*d,N*N)
            powers+=1
        need(val==exact_bare_and_cue(n)[0],'actual modular bare power full band')
    return checks,cells,powers
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bad-cap',action='store_true');ap.add_argument('--bad-cell',action='store_true');args=ap.parse_args()
    need(2*Q(9,20)**2+Q(251,1000)**2<B*B and (Q(251,1000)-Q(1,20))**2>Q(101,2500),'symbol and dyadic mass constants')
    small=small_controls();rows=[];dyadic_levels=0
    for n in range(3,56):
        N=P**n;bare,cue=exact_bare_and_cue(n)
        if n<=48:
            X=Q(7,4)*2*A*TAU*N*N
            E=1600*(n+1)*X*exp_up(X)/N
            need(E<Q(1,10**6),'exact early affine weighted error')
            V=bare+E;err=E
        else:
            s=TAU*N;ell=floor(Q(5,4)/s);need(1<=ell<=3*N//49,'valid Abel interval')
            def g(L):
                r=sqrt_up(L);return B*s*r+Q(2,3)*A*B*s*s*L*r+Q(1,2)*A*B*s*s*L
            def delta(L):
                q,r=divmod(L,ell);return q*g(ell)+g(r)
            u=ceil(Q(5*N,4));M=floor(Q(7*N,4))-u+1;D=1<<(M-1).bit_length()
            base=sqrt_up(16*(1+Q((2*n+1)*(M-1),N)))*delta(u)
            tail=Q(0);true_tail=Q(0);maxcell_ratio=Q(0)
            for j in range(D.bit_length()-1):
                L=1<<j;W,count=exact_max_weight_sum(u,M,L,N,n);need(count>0,'nonempty dyadic level')
                if args.bad_cell and n==55 and j==0:
                    upper=Q(0)
                else:
                    upper=16*Q(D,2*L)*(1+Q((2*n+1)*(L-1),N)) if count>16 else W
                need(W<=upper,'all cell maxima under registered coarse bound')
                tail+=sqrt_up(upper)*delta(L)
                true_tail+=sqrt_up(W)*delta(L)
                dyadic_levels+=1
            need(true_tail<=tail,'exact all-cell cross-check')
            err=base+tail;V=(sqrt_up(bare)+err)**2
            if n==54:
                need(err<Q(69564,10**9) and V<Q(1642950,10**6),'n54 strengthened guard')
            if n==55:
                need(base<Q(71661,10**7) and tail<Q(19149,10**7) and cue-V>Q(2001,2000) and V<Q(1666131952211,10**12),'n55 strengthened guard')
        cap=Q(1643,1000) if n<=54 else Q(5,3)
        if args.bad_cap and n==55:cap=Q('1.65')
        need(V<cap and cue-V>1,'registered full-band finite deficit')
        rows.append({'n':n,'bare':str(bare),'cue':str(cue),'physical_upper':str(up(V)),'error_upper':str(up(err)),'cue_minus_physical_lower':str(down(cue-V)),**({'all_cells_exact_error_upper':str(up(base+true_tail))} if n>=49 else {})})
    print(json.dumps(dict(scope='53 literal finite seven-power dimensions: exact arithmetic of affine closure and dyadic readout constants; analytic estimates retained; no spectrum computation or asymptotic BGS',small_direct_square_sums=small[0],small_direct_dyadic_cells=small[1],small_direct_bare_powers=small[2],large_dyadic_levels=dyadic_levels,rows=rows),sort_keys=True))
if __name__=='__main__':main()
