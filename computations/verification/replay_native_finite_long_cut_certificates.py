"""Exact finite N=41 h40/B8/r4 long-cut certificate, TRACE-992."""
import json
from fractions import Fraction

import numpy as np

from replay_native_hard_pilot_and_bare_center_blocks import (
    D, S, add, cert_compressions, chirp, fixed_recurrence, mul,
    normupper, require, scale, sub, trmult,
)
from trace992_support.cubic_quadrature import replay as cubic_quadrature


def long_universal_guard():
    from functools import lru_cache
    chirp()
    matrices,_=cert_compressions()
    C=[matrices[r,r] for r in range(5)]
    f,res=fixed_recurrence(C)
    h,B,cut=40,8,4
    G=[sub(f[j],f[j-5]) if j>=5 else f[j] for j in range(h)]
    ec=Fraction(2*D,S)
    er=Fraction(res,S*S)+4*ec*Fraction(max(normupper(a) for a in f),S)
    eg=2*h*er
    ng=[Fraction(normupper(g),S) for g in G]
    nc=[Fraction(normupper(c),S) for c in C]
    z=lambda:(np.zeros((D,D),dtype=object),np.zeros((D,D),dtype=object))
    @lru_cache(None)
    def grp(last,r):
        a=z()
        for k in range(r,last+1,5):a=add(a,G[k])
        return a
    @lru_cache(None)
    def cert_grp(last,r):
        return Fraction(normupper(grp(last,r)),S),len(range(r,last+1,5))*eg
    Y=[z() for s in range(5)]
    eY=[Fraction(0) for s in range(5)]
    eClip=[Fraction(0) for s in range(5)]
    for n in range(h):
        c=(h-n)-5*max(B-n,0)
        Y[n%5]=add(Y[n%5],scale(G[n],c*S*S))
        eY[n%5]+=abs(c)*eg
    shortL={}
    edges=0
    for i in range(h):
        for j in range(max(0,i-cut),i):
            if i//B==j//B:continue
            edges+=1;b=i-j;la=h-1-i;ra=j%B
            for u in range(5):
                if u>la:continue
                l=mul(grp(la,u),C[b])
                key=(ra,(b+u)%5)
                shortL[key]=add(shortL.get(key,z()),l)
                na,ea=cert_grp(la,u)
                for v in range(5):
                    if v>ra:continue
                    nb,eb=cert_grp(ra,v)
                    eClip[(b+u+v)%5]+=(na+ea)*(nc[b]+ec)*(nb+eb)-na*nc[b]*nb
    require(edges==40,"short boundary count")
    for (ra,j),left in sorted(shortL.items()):
        for v in range(5):
            if v<=ra:Y[(j+v)%5]=add(Y[(j+v)%5],mul(left,grp(ra,v)))
    eY=[a+b for a,b in zip(eY,eClip)]
    nY=[Fraction(normupper(y),S**3) for y in Y]
    nH={k:Fraction(normupper(v),S) for k,v in matrices.items()}
    center={};errs={}
    for p in range(5):
        for pp in range(5):
            u=(0,0);er=Fraction(0)
            for s in range(5):
                k=((p-s)%5,(pp-s)%5)
                u=add(u,trmult(Y[s],matrices[k]))
                er+=D*((nY[s]+eY[s])*(nH[k]+ec)-nY[s]*nH[k])
            center[p,pp]=(Fraction(int(u[0]),S**4)-20*(3240 if p==pp==0 else 40 if p*pp==0 else 0),Fraction(int(u[1]),S**4))
            errs[p,pp]=er
    def dec(x,upper):
        n=x.numerator*10**10
        q=(-(-n//x.denominator)) if upper else n//x.denominator
        return f"{'-' if q<0 else ''}{abs(q)//10**10}.{abs(q)%10**10:010d}"
    out={}
    for (p,pp),(x,y) in center.items():
        err=errs[p,pp]
        require(err<(Fraction(1) if p==pp==0 else Fraction(1,10)),"table width")
        if p!=pp:require(abs(x-(-804 if p*pp==0 else -4))<=err,"proved offdiagonal value")
        require(abs(y)<=err,"exactly real symmetry")
        out[f"{p},{pp}"]=[dec(x-err,False),dec(x+err,True)]
    W=lambda b:[sum(j*(9-abs(j)) for j in range(-8,9) if (b+j)%5==u) for u in range(5)]
    w,v=W(51),W(72)
    x=Fraction(0);err=Fraction(0)
    for p in range(5):
        for pp in range(5):
            a=Fraction(w[p]*v[pp],57600)
            k1=((p+21)%5,pp);k2=(p,(pp+21)%5)
            x+=a*(center[k1][0]+center[k2][0])
            err+=abs(a)*(errs[k1]+errs[k2])
    require(x-err>Fraction(8987,1000) and x+err<Fraction(8989,1000),"pilot contraction")
    return {"Y_errors": [dec(e,True) for e in eY],
            "max_error_upper": dec(max(errs.values()),True),
            "boxes": out,
            "rational_contract_bare": [dec(x-err,False),dec(x+err,True)]}

def interval_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def interval_neg(a):
    return -a[1], -a[0]


def interval_mul(a, b):
    vals = [x*y for x in a for y in b]
    return min(vals), max(vals)


def interval_scale(a, k):
    return interval_mul(a, (k, k))


def format_interval(a, places=10):
    t = 10**places
    vals = [a[0]*t, a[1]*t]
    lower = vals[0].numerator // vals[0].denominator
    upper = -((-vals[1].numerator) // vals[1].denominator)
    return [f"{'-' if k < 0 else ''}{abs(k)//t}.{abs(k)%t:0{places}d}"
            for k in (lower, upper)]


def cube_contractions(diag, c1, c2):
    zero = (Fraction(0), Fraction(0))
    c = [zero, c1, c2, interval_neg(c2), interval_neg(c1)]
    a, b = [c[(p-1)%5] for p in range(5)], [c[(p-2)%5] for p in range(5)]
    transverse, full = zero, zero
    for p in range(5):
        k = (p-1)%5
        u = interval_add(interval_mul(a[k], b[p]), interval_mul(a[p], b[k]))
        v = interval_mul(interval_add(a[p], interval_neg(a[k])),
                         interval_add(b[p], interval_neg(b[k])))
        if p == 0:
            # Only c2*(c2-c1) survives in the zero residue, with exact
            # affine relationship -2 for the full contrast.
            u = interval_mul(c2, interval_add(c2, interval_neg(c1)))
            v = interval_scale(u, -2)
        transverse = interval_add(transverse, interval_mul(diag[p], u))
        full = interval_add(full, interval_mul(diag[p], v))
    return transverse, full


def literal_bound(mass, moment):
    """Use unreduced clock L1 and first moment, also for negative powers."""
    h, length, blocks, cut, d = 40, 8, 5, 4, 41*81
    delta = Fraction(328, 10**80)
    x = 4*mass**2
    dx = 4*(2*mass*moment+21*mass**2)
    full = 2*h*d*(dx+x*h*(h-1))
    isolated = blocks*2*length*d*(dx+x*length*(length-1))
    short = h*d*(4*cut*dx+x*(8*cut*(h-1)+8*cut*h*(h-1)+2*cut*(cut+1)))
    return (full+isolated+short)*delta


def widen_literal(intervals, mistake):
    return [(lo-mistake, hi+mistake) for lo, hi in intervals]


def main():
    table = long_universal_guard()
    chi = cubic_quadrature()
    table_diag = [tuple(Fraction(v) for v in table["boxes"][f"{p},{p}"])
                  for p in range(5)]
    diag = [(a+(1604 if p==0 else 4), b+(1604 if p==0 else 4))
            for p,(a,b) in enumerate(table_diag)]
    c1, c2 = (tuple(Fraction(int(v), int(chi["Q"])) for v in chi[k])
              for k in ("c1", "c2"))
    radius_clip = literal_bound(11, 902)
    clip = widen_literal(cube_contractions(diag, c1, c2), radius_clip)
    require(clip[0][0]>1017 and clip[1][1]<-2035, "literal clipped cubic signs")
    pi0, pi1 = (Fraction(int(v), int(chi["Q"])) for v in chi["pi"])
    L = Fraction(41,4)
    b0, b1 = (2*p**3/(5*L**2) for p in (pi0, pi1))
    radius_all = literal_bound(6*10**13, 5*10**15)
    all_clocks = widen_literal(cube_contractions(diag, (2*b0,2*b1),(b0,b1)),
                               radius_all)
    require(all_clocks[0][0]>901 and all_clocks[1][1]<-1803,
            "literal all-integer cubic signs")
    require(diag[0][1]<-64000 and max(abs(x) for pair in diag[1:] for x in pair)<7,
            "one-sided diagonal guards")
    require(Fraction(117,1000)<b0<=b1<Fraction(119,1000), "cubic weight b")
    def tail(a, M):
        return L*M*Fraction(3,5)/(2*pi0*a)
    require(tail(11,Fraction(116,100))<Fraction(104,1000)
            and tail(32,Fraction(116,100))<Fraction(36,1000), "main residue tails")
    require(2*b1+tail(11,2)<Fraction(418,1000)
            and 2*b1+tail(32,2)<Fraction(300,1000), "other residue tails")
    # Remaining analytic constants are proved in the source note. This checks
    # their signed consequence without numerically evaluating the lower tail.
    upper = -64000*Fraction(13,1000)*Fraction(198,1000) \
             + 4*7*Fraction(418,1000)*Fraction(300,1000) + radius_all
    require(upper < -160, "one-sided literal full-q sign")
    rr=tuple(Fraction(v) for v in table["rational_contract_bare"])
    # Full generic perturbation bound with unreduced rational masses is safe.
    rat0=widen_literal([rr], literal_bound(1,93))[0]
    require(rat0[0]>8 and rat0[1]<9, "literal rational sign")
    print(json.dumps({
        "parameters":{"N":41,"h":40,"B":8,"r":4,"q":21,"anchors":[51,72]},
        "table":table,
        "cubic_weights":chi,
        "rational_literal_transverse":format_interval(rat0),
        "clipped_literal":[format_interval(x) for x in clip],
        "all_integer_literal":[format_interval(x) for x in all_clocks],
        "one_sided_literal_full_q_upper":format_interval((upper,upper))[1],
    },sort_keys=True,separators=(",",":")))


if __name__=="__main__":
    main()
