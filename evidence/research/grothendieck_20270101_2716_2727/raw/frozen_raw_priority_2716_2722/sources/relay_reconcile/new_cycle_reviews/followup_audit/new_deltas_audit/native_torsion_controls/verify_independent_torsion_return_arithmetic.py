#!/usr/bin/env python3
"""Independent exact torsion/conductor/weighted Riemann controls; no spectral closure."""
from fractions import Fraction as F
import itertools, math, json, random
import numpy as np

def require(t,msg):
    if not t: raise RuntimeError(msg)
P=41
L=(3,-4,-2,3)
R=(3,4,2,3)
I=(1,0,0,1)
def mul(A,B,mod=None):
    a,b,c,d=A;e,f,g,h=B
    q=(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
    return tuple(x%mod for x in q) if mod else q
def power(A,n,mod=None):
    X=I
    while n:
        if n&1: X=mul(X,A,mod)
        n//=2;A=mul(A,A,mod)
    return X
def det(A):return A[0]*A[3]-A[1]*A[2]
def valuation(j):
    if j==0:return 10000
    a=0
    while j%P==0:a+=1;j//=P
    return a
rng=random.Random(31022027)
counts={'matrix_dates':0,'conductor_vectors':0,'coordinate_twist':0,'weighted_clock_sums':0,'inverse_fourier_l1':0}
for a in (1,2,3):
    M=P**a;d=5*P**(a-1);A=I
    # Every date in each full actual order cycle, including all p-adic strata.
    vectors=[];hits={}
    for c in range(1,a+1):
        for t in range(8):
            v=(rng.randrange(P**c),rng.randrange(P**c))
            if v[0]%P==0 and v[1]%P==0: v=(v[0]+1,v[1])
            k=(P**(a-c)*v[0],P**(a-c)*v[1]);vectors.append((c,k));hits[(c,k)]=0
    for j in range(d):
        X=tuple((u-v)%M for u,v in zip(A,I));v=0 if j%5 else min(a,1+valuation(j));p0=P**v
        require(all(x%p0==0 for x in X),'p-adic matrix divisibility')
        if v<a:require(det(tuple(x//p0 for x in X))%P!=0,'scaled difference not invertible')
        for c,k in vectors:
            zero=((X[0]*k[0]+X[2]*k[1])%M==0 and (X[1]*k[0]+X[3]*k[1])%M==0)
            if zero:hits[(c,k)]+=1
            require(zero==(j%(5*P**(c-1))==0),'exact conductor period/annihilator')
            counts['conductor_vectors']+=1
        counts['matrix_dates']+=1;A=mul(A,L,M)
    require(A==I,'cycle order')
    for (c,k),h in hits.items():require(F(h,d)==F(1,5*P**(c-1)),'conductor count Fourier echo')
# Physical theta and cover x distinction. R^(5 p^(c-1))-I kills theta.
for c in (1,2,3):
    d=5*P**(c-1);N=P**c;A=power(R,d);D=tuple(x-y for x,y in zip(A,I))
    for v in [(1,0),(0,1),(P-1,2),(4,7)]:
        theta=tuple(F(x,P**c) for x in v);cover=tuple(t/N for t in theta)
        h=(N*(D[0]*cover[0]+D[1]*cover[1]),N*(D[2]*cover[0]+D[3]*cover[1]))
        require(all(x.denominator==1 for x in h),'actual compatible endpoint deck')
        require(tuple(N*x%1 for x in cover)==tuple(t%1 for t in theta),'actual physical theta')
        require(any(t%1!=0 for t in theta),'nonzero theta')
        require(all(N*t%1==0 for t in theta),'naive cover theta would give pin')
        counts['coordinate_twist']+=1
# Exact weighted sums on multiples d of the tent-squared, integer floor bounds.
def pow_sum(n,k):
    if n<=0:return 0
    if k==0:return n
    if k==1:return n*(n+1)//2
    if k==2:return n*(n+1)*(2*n+1)//6
    if k==3:return (n*(n+1)//2)**2
    raise RuntimeError('unsupported degree')
def ceilq(a,b):return -(-a//b)
def sum_piece(N,d,lo_num,lo_den,hi_num,hi_den,sg,c,include_lower=True):
    lo=ceilq(lo_num*N,lo_den*d)
    if not include_lower and lo_num*N%(lo_den*d)==0:lo+=1
    hi=(hi_num*N)//(hi_den*d)
    if hi<lo:return F(0),F(0)
    S=[d**k*(pow_sum(hi,k)-pow_sum(lo-1,k)) for k in range(4)]
    # w=16*(sg*4m/N+c)^2, normalized weighted w and m*w/N.
    w=F(16)*(F(16*S[2],N**2)+F(sg*8*c*S[1],N)+c*c*S[0])/N
    uw=F(16)*(F(16*S[3],N**2)+F(sg*8*c*S[2],N)+c*c*S[1])/N**2
    return w,uw
def sums(N,d):
    x=sum_piece(N,d,5,4,3,2,1,-5);y=sum_piece(N,d,3,2,7,4,-1,7,False)
    return tuple(xi+yi for xi,yi in zip(x,y))
def compute(N,n):
    w,uw=sums(N,1);w5,uw5=sums(N,5);pos=uw-uw5;sel=(w-w5)-(uw-uw5)
    for a in range(1,n):
        wa,ua=sums(N,5*P**(a-1));wb,ub=sums(N,5*P**a);wa-=wb;ua-=ub
        frac=F((P+1)*P**a+4-P,5*P**(2*a))
        pos+=ua*frac;sel+=(wa-ua)*F(1,P**(2*a))
    wa,ua=sums(N,5*P**(n-1));frac=F((P+1)*P**n+4-P,5*P**(2*n))
    pos+=ua*frac;sel+=(wa-ua)*F(1,P**(2*n))
    return w,uw,pos,sel
# Independent literal finite loop at modest N verifies the exact progression formula.
for n in (1,2,3):
    N=P**n;W=F(0);U=F(0);Z=F(0);T=F(0)
    for m in range(ceilq(5*N,4),7*N//4+1):
        u=F(m,N);w=16*max(0,1-4*abs(u-F(3,2)))**2/N
        if m%5:frac=F(1);sel=F(1)
        else:
            a=min(n,1+valuation(m));frac=F((P+1)*P**a+4-P,5*P**(2*a));sel=F(1,P**(2*a))
        W+=w;U+=u*w;Z+=u*w*frac;T+=(1-u)*w*sel
    require((W,U,Z,T)==compute(N,n),'literal exact weighted sum vs progression formula')
    counts['weighted_clock_sums']+=len(range(ceilq(5*N,4),7*N//4+1))
c0=F(36146,43075);cs=F(6893,8615);rows=[]
for n in (1,2,3,4,5,6,7,8):
    N=P**n;w,u,z,t=compute(N,n)
    require(abs(w-F(8,3))<=F(100,N),'Riemann mass error')
    require(abs(u-4)<=F(100,N),'Riemann first moment error')
    require(abs(z-4*c0)<=F(100,N),'positive zero-charge Riemann error')
    require(abs(t+F(4,3)*cs)<=F(100,N),'selected compensation zero-charge Riemann error')
    rows.append({'n':n,'positive_error':float(abs(z-4*c0)),'selected_error':float(abs(t+F(4,3)*cs))})
    counts['weighted_clock_sums']+=1
# Counting l1 inverse-Fourier inequality on full nontrivial order-p quotient.
rs=np.random.default_rng(20270101);m=P;q=np.arange(m);a,b=np.meshgrid(q,q,indexing='ij')
for trial in range(12):
    e=rs.normal(size=(m,m))+1j*rs.normal(size=(m,m));e*=rs.random((m,m))<0.03
    inv=np.fft.ifft2(e)
    require(np.sum(np.abs(inv))<=np.sum(np.abs(e))+1e-10,'normalized inverse Fourier counting l1')
    # A single coefficient reaches equality, so no extra group-order factor is necessary.
    e[:]=0;e[trial,2*trial%m]=complex(2,-1);inv=np.fft.ifft2(e)
    require(abs(np.sum(np.abs(inv))-abs(e[trial,2*trial%m]))<1e-10,'one-character sharp l1')
    counts['inverse_fourier_l1']+=2
print(json.dumps({'status':'PASS','counts':counts,'exact_geometric_zero_fraction':str(c0),'exact_selected_zero_fraction':str(cs),'exact_progression_errors':rows,'scope':'finite exact arithmetic and normalized Fourier, not native unmatched trace or Sine2'},sort_keys=True,indent=2))
