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
import math,cmath,random
def main():
    for angles in fixtures:
        N=Nof(angles)
        for q in [Q(1,2),Q(2,3),Q(3,4)]:
            a,d=inner(angles,q);b=q**N
            ok('unit_mass_F_rational_Gram',norm2(a,d)==1)
            ga=[u-b*v for u,v in zip(a,d)];gd=[v-b*u for u,v in zip(a,d)]
            ok('mobius_G_exact_zero_and_inner',ga[0]==0 and norm2(ga,gd)==1)
            for r in [Q(1,5),Q(2,3),Q(3,4),Q(5,6)]:
                x,y=r**(2*N),b*b
                floor=(x+y-2*x*y)/(1-x*y)
                close=LN(angles,r,q); upper=LN([('s',Q(1))]*N,r,q)
                Gnorm=norm2(scale(ga,r),scale(gd,r)); m=(1-b)/(1+b)
                ok('exact_bounded_extrema',floor<=close<=upper)
                ok('exact_area_defect_sandwich',m*m*(Gnorm-x)<=close-floor and close-floor<=(Gnorm-x)/(m*m))
                isreg=all(w==0 for w in d[1:N]); clustered=len(set(angles))==1 and angles[0][0]=='s'
                ok('strict_min_iff_regular', (close==floor)==isreg)
                ok('strict_max_iff_coincident', (close==upper)==clustered)
                # Same real-radius random-origin coupling at z=iy, the exact per-hook
                # residual <||G(r².)-r^(2N)G(.)||²> computed in rational arithmetic.
                r2=r*r;rho=r2**N
                gap=norm2(scale(ga,r2),scale(gd,r2))+rho*rho-2*rho*Gnorm
                ok('exact_analytic_coupling_L2_zero_iff_regular',gap>=0 and (gap==0)==isreg)
            # Exact subharmonic |F|^(2k) order plus higher winding.
            for k in [2,3]:
                a2=d2=[Q(1)]
                for _ in range(k): a2=cv(a2,a);d2=cv(d2,d)
                r=Q(3,4); R=r**N; c=dd=[Q(1)]
                for _ in range(k): c=cv(c,[b,R]);dd=cv(dd,[1,b*R])
                L=norm2(scale(a2,r),scale(d2,r));Lreg=norm2(c,dd)
                ok('subharmonic_orders_two_four_six',L>=Lreg)
                ok('strict_higher_order_endpoint',(L==Lreg)==all(w==0 for w in d[1:N]))
    # Quantitative counting lower bound and strictness, expressed in logs on
    # an integer grid; all-zero coordinates model preimages exactly at radius.
    for n in range(1,7):
        for exps in product(range(-2,3),repeat=n):
            d=sum(max(v,0) for v in exps)-max(sum(exps),0)
            ok('fiber_positive_part_and_strictness',d>=0 and ((d>0)==(min(exps)<0<max(exps))))
    # Empirical angle-integration check of arbitrary unsymmetric configurations
    # independent of real-coefficient Yule--Walker implementation.
    rng=random.Random(30122026); M=2048
    for N in [2,3,4,7,10]:
        for A,B in [(0.8,1.3),(2.3,1.1),(2.2,2.2),(3.1,0.9)]:
            r=math.exp(-A/(2*N));q=math.exp(-B/(2*N));x=math.exp(-A);y=math.exp(-B);lo=(x+y-2*x*y)/(1-x*y)
            def vals(angs):
                roots=[cmath.exp(1j*a) for a in angs]
                val=0.
                for j in range(M):
                    v=cmath.exp(2j*math.pi*j/M)*r;h=1+0j
                    for u in roots:h*= (v-q*u.conjugate())/(1-q*u*v)
                    val+=abs(h)**2
                return val/M
            theta=rng.random()*6
            clock=[theta+2*math.pi*j/N for j in range(N)]
            found=vals(clock); top=vals([theta]*N)
            ok('quadrature_rotated_regular_closed_form',abs(found-lo)<4e-11)
            for perturb in [0.07,0.4,1.5]:
                aa=[v+perturb*(rng.random()-0.5) for v in clock]
                zz=vals(aa)
                ok('quadrature_generic_strict_extrema',zz>lo+1e-10 and zz<top-1e-10)
    result()
if __name__=='__main__': main()
