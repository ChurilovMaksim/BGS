#!/usr/bin/env python3
"""Exact finite second-jet Fourier, signed phase splitting and remainder
budget checks for TRACE-2058. Not an analytic quantum-gap proof.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import json

def main():
    def z(a=0,b=0): return F(a),F(b)
    def add(a,b): return a[0]+b[0],a[1]+b[1]
    def neg(a): return -a[0],-a[1]
    def sub(a,b): return add(a,neg(b))
    def mul(a,b): return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]
    def cj(a): return a[0],-a[1]
    def sc(a,t): return a[0]*t,a[1]*t
    def n2(a): return a[0]**2+a[1]**2
    def div(a,b): return sc(mul(a,cj(b)),1/n2(b))
    def power(a,k):
        b=z(1)
        for _ in range(k): b=mul(b,a)
        return b
    ZERO=z()
    def det(a,b): return a[0]*b[1]-a[1]*b[0]
    def Ltr(k): return 3*k[0]-2*k[1],-4*k[0]+3*k[1]

    # Independent direct Fourier formula, including ordinary-half sign.
    r={0:F(1),1:F(1,2),-1:F(1,2),7:F(-1,2),-7:F(-1,2),
       6:F(-1,4),-6:F(-1,4),8:F(-1,4),-8:F(-1,4)}
    rh=lambda h:r.get(h,F(0))
    g={}
    for h in range(-9,10):
        g[h,0]=z(F(abs(h)==7,2)+rh(h)/10,-(rh(h-1)-rh(h+1))/200)
    for h,u in r.items():
        g[h,1]=sc(z(F(-3,1000),F(-4,1000)),(-1)**(h%2)*u)
        g[-h,-1]=cj(g[h,1])
    g={k:v for k,v in g.items() if v!=ZERO}
    assert all(g[neg(k)]==cj(v) for k,v in g.items())

    # Independent double bracket convolution, with 4 pi² removed.
    # [V_a,V_b]/(-2 pi i)=det(a,b)V_(a+b); the two factors from
    # X=-i g V and [X,e2]=-2 pi b2 g V give positive 4 pi².
    dbl=defaultdict(lambda:ZERO)
    for a,ga in g.items():
        for b,gb in g.items():
            dbl[add(a,b)]=add(dbl[add(a,b)],sc(mul(ga,gb),b[1]*det(a,b)))
    C={}
    for n in (0,1,6):
        k=(n,1)
        direct=ZERO
        for h in range(-9,10):
            direct=add(direct,sc(mul(g.get((h,0),ZERO),g.get((n-h,1),ZERO)),h))
        assert dbl[k]==direct
        C[n]=div(direct,g[k])
    assert C=={0:z(0,F(1,400)),1:z(F(-1,20),F(1,400)),6:z(7,F(21,400))}
    assert C[6][1]-C[0][1]==F(1,20)
    assert C[0][1]==C[1][1]
    # Distinguish the exact second-jet phase change from first-order locking.
    sstar=div(cj(g[0,1]),g[0,1])
    assert all(div(cj(g[n,1]),g[n,1])==sstar for n in C)
    tau=F(1,10**80)
    # Rational pi stand-in only for an exact finite second-jet sanity check;
    # the rigorous interval bounds below use 3<pi<4.
    p=F(314159265358979323846,10**20)
    ratio={}
    for n in C:
        alpha=mul(g[n,1],sub(z(1),sc(C[n],p*tau)))
        ratio[n]=div(cj(alpha),alpha)
        assert n2(ratio[n])==1
    gen=mul(ratio[0],power(div(ratio[1],ratio[0]),6))
    assert n2(sub(gen,ratio[6]))>tau*tau/25
    # Negative control: remove the odd horizontal component, so all C_n real,
    # then exactly all three second-jet phases lock.
    for n in C:
        real_C=z(C[n][0])
        alpha=mul(g[n,1],sub(z(1),sc(real_C,p*tau)))
        assert div(cj(alpha),alpha)==sstar

    # First-jet shear average vanishes for vertical e2 (all active k2=±1).
    vertical_active=[k for k in g if k[1]!=0]
    assert all(abs(k[1])==1 and Ltr(k)[1]!=0 for k in vertical_active)
    # S J = J L^T and determinant preservation.
    J=lambda a:(a[1],-a[0])
    S=lambda a:(3*a[0]+4*a[1],2*a[0]+3*a[1])
    for k in product(range(-10,11),repeat=2):
        assert S(J(k))==J(Ltr(k))
    # Both horizontal triangle and vertical bracket lattice path.
    b,c,d=map(Ltr,((1,0),(6,1),(7,1)))
    assert add(b,c)==d and det(b,c)==1 and all(a[0]!=0 for a in (b,c,d))
    v0,v1,v6=map(Ltr,((0,1),(1,1),(6,1)))
    h=sub(v1,v0)
    assert det(v1,neg(v0))==-1
    w=v0
    for j in range(6):
        assert det(h,w)==1 and det(neg(h),neg(w))==1
        w=add(h,w)
        assert w==Ltr((j+1,1))
    assert w==v6
    for j in range(6):
        assert det(w,neg(h))==1
        w=sub(w,h)
    assert w==v0

    # Remainder constants with conservative exact rational bounds.
    M0,M1,M2,M3=30,10**4,10**7,10**8
    assert 2*8**3*10**4 < M3
    ad2=M0*M2+M1*M1
    D_ad2=M0*M3+3*M1*M2
    ad3=M0*D_ad2+M1*ad2
    assert ad2<=4*10**8 and ad3<10**14
    assert 2*ad3/6<10**16
    assert 7*10**16+2*10**25<10**28
    relative=F(10**28)*tau*tau/(F(6,800))
    assert relative<10**32*tau*tau
    assert 32*tau+10**32*tau*tau<F(1,2) # pi<4, |C|<8
    # For |z|≤32tau+1e32 tau², ratio expansion error bounded by
    # 2e32 tau² + 2|z|²/(1-|z|). This is far below the stated 1e35 tau².
    bound=32*tau+10**32*tau*tau
    assert 2*10**32*tau*tau+2*bound*bound/(1-bound)<10**35*tau*tau
    assert F(6,20)*tau-2*10**35*tau*tau>tau/4
    assert 12*10**35*tau*tau<tau/100
    assert tau/4-tau/100>tau/5
    print(json.dumps({"result":"PASS","C_0":[str(x) for x in C[0]],"C_1":[str(x) for x in C[1]],"C_6":[str(x) for x in C[6]],"native_double_bracket_terms":len(g)**2,"active_vertical_modes":len(vertical_active),"phase_mismatch_lower_literal":"tau/5","bracket_path_length":6,"third_derivative_bound":ad3,"scope":"finite exact arithmetic and Taylor budget only"},sort_keys=True))

if __name__ == "__main__":
    main()
