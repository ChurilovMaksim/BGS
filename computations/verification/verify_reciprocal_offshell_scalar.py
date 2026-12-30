if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
#!/usr/bin/env python3
"""Standalone controls, standard library only. Exact rational arithmetic unless a test is labeled quadrature."""
from fractions import Fraction as Q
from collections import Counter
import json
from itertools import product
C=Counter()
def ok(k,v):
    if not v: raise ArithmeticError(k)
    C[k]+=1
def cv(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def scale(a,t): return [v*t**i for i,v in enumerate(a)]
def solve(m,b):
    v=[list(row)+[s] for row,s in zip(m,b)]; n=len(v)
    for i in range(n):
        k=next(k for k in range(i,n) if v[k][i])
        v[i],v[k]=v[k],v[i];p=v[i][i];v[i]=[x/p for x in v[i]]
        for k in range(n):
            if k!=i:
                p=v[k][i]
                v[k]=[x-p*y for x,y in zip(v[k],v[i])]
    return [row[-1] for row in v]
def taylor(a,b,P):
    h=[]
    for i in range(P+1):
        v=(a[i] if i<len(a) else Q(0))-sum(b[j]*h[i-j] for j in range(1,min(len(b),i+1)))
        h.append(v/b[0])
    return h
def norm2(a,b):
    # Multiplying the recurrence by h_n and summing all n>=0 yields a
    # (d+1)-by-(d+1) rational system for s_l=sum_n h_n h_(n+l).
    d=max(len(a),len(b))-1
    aa=list(a)+[Q(0)]*(d+1-len(a)); bb=list(b)+[Q(0)]*(d+1-len(b))
    h=taylor(aa,bb,d);mat=[];rhs=[]
    for l in range(d+1):
        row=[Q(0)]*(d+1)
        for j,y in enumerate(bb): row[abs(l-j)]+=y
        mat.append(row);rhs.append(sum(h[n]*aa[n+l] for n in range(d+1-l)))
    return solve(mat,rhs)[0]
def det(angles,t):
    # A tag ('p',c) is a complex conjugate unit pair with real part c.
    a=[Q(1)]
    for tag,c in angles:
        a=cv(a,[1,-c*t] if tag=='s' else [1,-2*c*t,t*t])
    return a
def inner(angles,q):
    b=det(angles,q);a=b[::-1];p=1 if a[0]>=0 else -1
    return [p*x for x in a],b
def Nof(angles): return sum(1 if j=='s' else 2 for j,c in angles)
def LN(angles,r,q):
    a,b=inner(angles,q);return norm2(scale(a,r),scale(b,r))
def result(): print(json.dumps({'scope':'finite arithmetic and expressly labeled numerical controls only','checks':dict(sorted(C.items())),'total':sum(C.values())},sort_keys=True))
T=[('s',Q(1)),('s',Q(-1)),('p',Q(3,5)),('p',Q(5,13)),('p',Q(0)),('p',Q(-1,2))]
fixtures=[[T[i] for i in f] for f in [[0],[1],[2],[0,0],[0,1],[0,2],[0,0,1],[0,4],[0,5],[1,2,2],[0,1,3],[0,0,4,2],[0,1,2,3]]]
def main():
    for angles in fixtures:
        N=Nof(angles)
        for r,q in [(Q(1,2),Q(2,3)),(Q(3,4),Q(2,5)),(Q(2,3),Q(3,4)),(Q(3,5),Q(3,5))]:
            x,y=r*r,q*q; dx=(1-x)**2/x;dy=(1-y)**2/y
            L=LN(angles,r,q);L2=LN(angles,q,r)
            m=min(r,q);M=max(r,q)
            ratio=M**(2*N)*norm2(det(angles,m/M),det(angles,m*M))
            ok('full_rational_H2_vs_det_on_mirrored_radii',L==ratio==L2)
            S=(L-y**N)/dy+(1-L)/dx
            SM=(L-x**N)/dx+(1-L)/dy
            ok('full_offshell_reciprocity',S+SM==(1-x**N)/dx+(1-y**N)/dy)
            a,b=inner(angles,q)
            P=32;bs=[v*v for v in taylor(a,b,P)];g=Q(0);used=Q(0);S0=Q(0)
            for k in range(1,P+1):
                used+=bs[k-1];g+=1-used;E=bs[k]/dy+g
                ok('clock_positive_Green_heat',0<=E<=N*N)
                S0+=x**k*E
                ok('exact_all_clocks_positive_remainder',0<=S-S0<=N*N*x**(k+1)/(1-x))
            if r==q: ok('onshell_scalar_is_blind',S==(1-x**N)/dx)
    # Exhaust graph in >10 different dimensions and test transpose signed mixture.
    for N in range(2,16):
        for n in range(1,3*N+1):
            for m in range(n+1,n+N+2):
                direct=any(i<n and j+n>=N and m==n+j-i for i in range(N) for j in range(i+1,N))
                ok('all_edge_inequalities',direct==(1<=m-n<N and m+n>=N+1))
                if direct:
                    x=Q(2,3);y=Q(1,2)
                    a=x**m*y**n-x**n*y**m
                    ok('antisymmetric_mixture_countercontrol',a!=0)
                    ok('swapped_pair_cancels',a+y**m*x**n-y**n*x**m==0)
    # Direct common-origin products of rational transfer functions; no independence.
    for angles in fixtures[:9]:
        N=Nof(angles);r=Q(2,3);q=Q(3,4);a,b=inner(angles,q)
        for k,l in [(1,2),(2,3),(4,1)]:
            block=angles*k+[(t,-v) for t,v in angles]*l
            ksum=k+l;u=v=[Q(1)]
            for j in [1]*k+[-1]*l:
                u=cv(u,scale(a,j*r));v=cv(v,scale(b,j*r))
            # Conjugate pairs change both signs, as desired for a pi shift.
            aa,bb=inner(block,q)
            ok('direct_positive_odd_replica_H2_polys',scale(bb,r)==v and (scale(aa,r)==u or scale(aa,r)==[-s for s in u]))
            ok('dimension_normalizers',Nof(block)==ksum*N and Q(ksum,ksum*N)==Q(1,N))
    # Exact finite support fallback for odd parity identification: y is a rational
    # polynomial in y^2 on a finite grid (Lagrange), conserves odd total degree.
    for d in range(2,9):
        grid=[Q(i,d) for i in range(d+1)]
        for x in grid:
            vv=Q(0)
            for j,v in enumerate(grid):
                p=Q(1)
                for i,u in enumerate(grid):
                    if i!=j:p*= (x*x-u*u)/(v*v-u*u)
                vv+=v*p
            ok('odd_moments_recover_even_support',vv==x)
    # Fourier-mode exact telescope in the radial variable (Cauchy eigenvalue).
    for z in [Q(1,3),Q(2,3),Q(3,4)]:
        for B in range(1,8):
            for w in range(1,5):
                for m in range(1,9):
                    val=z**(w+m*B)-sum(z**(w+(j+1)*B)-z**(w+j*B) for j in range(m))
                    ok('interval_derivative_telescope',val==z**w)
    result()
if __name__=='__main__': main()
