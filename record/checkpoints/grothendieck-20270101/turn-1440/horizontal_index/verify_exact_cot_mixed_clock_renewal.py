#!/usr/bin/env python3
"""Independent exact finite renewal/zero-clock/profile checks; no original-script imports."""
from fractions import Fraction as F
from math import comb,factorial
from itertools import product
import random,json

def require(c,label):
    if not c:raise RuntimeError(label)
# Gaussian rational and univariate polynomials (Low degree coefficient lists).
Z=(F(0),F(0));O=(F(1),F(0));I=(F(0),F(1))
def g(x):return (F(x),F(0))
def ga(a,b):return (a[0]+b[0],a[1]+b[1])
def gn(a):return (-a[0],-a[1])
def gm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def gc(a):return (a[0],-a[1])
def gp(a,n):
    r=O
    for _ in range(n):r=gm(r,a)
    return r
def trim(a):
    while a and a[-1]==Z:a.pop()
    return a
P0=[];P1=[O];V=[Z,O];C=[O,gn(O)]
def pa(a,b):return trim([ga(a[i] if i<len(a) else Z,b[i] if i<len(b) else Z) for i in range(max(len(a),len(b)))])
def pn(a):return [gn(x) for x in a]
def ps(a,b):return pa(a,pn(b))
def pm(a,b):
    if not a or not b:return []
    q=[Z]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):q[i+j]=ga(q[i+j],gm(x,y))
    return trim(q)
def sc(a,b):return trim([gm(x,b) for x in a])
def pp(a,n):
    q=P1
    for _ in range(n):q=pm(q,a)
    return q
def pc(a):return [gc(x) for x in a]
def integral(poly,N,power=0):
    # ∫_0^1 (1-v)^N poly(v) v^-power dv, exact rational beta.
    out=Z
    for j,c in enumerate(poly):
        if c==Z:continue
        require(j>=power,('nonintegrable',poly,N,power))
        beta=F(factorial(j-power)*factorial(N),factorial(j-power+N+1))
        out=ga(out,gm(c,g(beta)))
    require(out[1]==0,('imag integral',out));return out[0]
def sm(a,b,m):
    # x series coefficients are v polys
    out=[[] for _ in range(m+1)]
    for i,x in enumerate(a[:m+1]):
        for j,y in enumerate(b[:m+1-i]):out[i+j]=pa(out[i+j],pm(x,y))
    return out
def sp(a,n,m):
    q=[P1]+[[] for _ in range(m)]
    for _ in range(n):q=sm(q,a,m)
    return q
def sa(a,b,m):return [pa(a[i] if i<len(a) else [],b[i] if i<len(b) else []) for i in range(m+1)]
def ss(a,b,m):return [sc(x,b) for x in a[:m+1]]+[[] for _ in range(m+1-len(a))]
def comp(s,k):
    if k==1:return [(s,)]
    return [(x,)+rest for x in range(s+1) for rest in comp(s-x,k-1)]
def A_coeff(roots,m):
    # A_v(z)=∏(1-a z)/(1-(1-v)a z); each nonconstant coefficient -v(1-v)^(j-1)a^j.
    out=[P1]+[[] for _ in range(m)]
    for a in roots:
        f=[P1]+[sc(pm(V,pp(C,j-1)),gn(gp(a,j))) for j in range(1,m+1)]
        out=sm(out,f,m)
    return out
def W_series_G(roots,m):
    # independently previous exact mixed sum of squares formula: for all α with 1<=|α|<=m,
    # [z^m] A_v(z)∏ (v z a_i/(1-(1-v)z a_i))^α_i.
    A=A_coeff(roots,m)
    factors=[]
    for a in roots:
        f=[[]]+[sc(pm(V,pp(C,j-1)),gp(a,j)) for j in range(1,m+1)]
        factors.append([sp(f,n,m) for n in range(m+1)])
    out=[]
    for n in range(1,m+1):
        for alpha in comp(n,len(roots)):
            y=A
            for i,h in enumerate(alpha):
                if h:y=sm(y,factors[i][h],m)
            out=pa(out,pm(y[m],pc(y[m])))
    return out,A

def C_delta(m):
    out=[[] for _ in range(m+1)];out[1]=pn(pp(V,2)) # here V is u
    for n in range(2,m+1):
        a=pm([O,g(-2)],out[n-1])
        for j in range(1,n):a=ps(a,pm(out[j],out[n-j]))
        out[n]=a
    return out

def C_inverse_power(N,m):
    delta=C_delta(m);out=[P1]+[[] for _ in range(m)]
    for j in range(1,m+1):
        out=sa(out,ss(sp(delta,j,m),g((-1)**j*comb(N+j-1,j)),m),m)
    return out

def main():
    counts={k:0 for k in ('zero_clock_beta','mix_identity','column_capacity','signed_profile_transform','finite_row_kernel','finite_endpoint_mass')}
    roots_pool=[O,gn(O),I,gn(I),(F(3,5),F(4,5)),(F(5,13),F(-12,13))]
    rng=random.Random(996101)
    for N in range(1,8):
        inv=C_inverse_power(N,10)
        for m in range(1,11):
            v=integral(inv[m],N,2)
            require(v==F(N,N+m),('zero clock',N,m,v));counts['zero_clock_beta']+=1
    for N in range(1,6):
        for trial in range(4):
            roots=[rng.choice(roots_pool) for _ in range(N)]
            for m in range(1,6):
                old,A=W_series_G(roots,m)
                prior=integral(old,N,2) # strip 4π/N from Qmix/m²
                total=F(N,N+m)
                for p in range(1,m):total-= (m-p)*integral(pm(A[p],pc(A[p])),N+m-p-1)
                require(prior==total,('mix identity',N,trial,m,prior,total));counts['mix_identity']+=1
                require(0<=total<=F(N,N+m),('column capacity',N,m,total));counts['column_capacity']+=1
    for N in range(1,6):
        m=5
        invC=C_inverse_power(1,m)
        invN=C_inverse_power(N,m)
        # formal v(x,u)=1−(1−u)/C, each x coefficient polynomial u.
        v=[V]+[pn(pm(C,invC[n])) for n in range(1,m+1)]
        for trial in range(8):
            W=[Z,Z]+[g(rng.randint(-5,5)) for _ in range(2+rng.randrange(4))]
            W=trim(W)
            WV=[[] for _ in range(m+1)]
            for i,c in enumerate(W):
                if c!=Z:WV=sa(WV,ss(sp(v,i,m),c,m),m)
            out=sm(invN,WV,m)
            require(integral(out[0],N,2)==integral(W,N,2),('profile n0',N,W));counts['signed_profile_transform']+=1
            for n in range(1,m+1):
                lhs=integral(out[n],N,2);rhs=-n*integral(W,N+n-1)
                require(lhs==rhs,('profile',N,n,W,lhs,rhs));counts['signed_profile_transform']+=1
            for L in (1,3,7):
                partial=sum(n*integral(W,N+n-1) for n in range(1,L+1))
                remainder=integral(pm(W,pm(pp(C,L),[O,g(L)])),N,2)
                require(partial+remainder==integral(W,N,2),('finite row',N,W,L));counts['finite_row_kernel']+=1
    for L in range(1,11):
        # Endpoint beta for m/k=1 artificial pure linear M0(v)=v; this exact output kernel has mass 1.
        # Test finite prefix + exact tail with N arbitrary dbar normalized; prior integral sums above general.
        for N in range(1,6):
            partial=sum(F(2*n,(N+n)*(N+n+1)*(N+n+2)) for n in range(1,L+1))
            tail=F(1,N+L+1)+F(L,(N+L+1)*(N+L+2))
            require(partial+tail==F(1,N+1),('endpoint mass',N,L,partial,tail));counts['finite_endpoint_mass']+=1
    print(json.dumps({'status':'PASS','counts':counts,'scope':'exact Gaussian-rational previous mixed sum-of-squares vs new renewal, universal zero-cycle beta, signed polynomial profile transforms and finite row/tail identities'},sort_keys=True,indent=2))
if __name__=='__main__':main()
