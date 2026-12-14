#!/usr/bin/env python3
"""Exact arithmetic and finite stress tests for the native partial cubic bound.

This reads the literal symbol and signed quadratic data from the companion
TRACE-743 replay.  It does not establish the analytic Schatten inequalities
or an assertion about the full Heisenberg band.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt
from itertools import product
from pathlib import Path
import hashlib
import json
import runpy

def need(cond, msg):
    if not cond:
        raise ArithmeticError(msg)


def root_up(x, prec=10**10):
    need(x >= 0, "sqrt on negative argument")
    y = isqrt((x * prec**2)//1)
    if y*y < x*prec**2:
        y += 1
    need(F(y*y,prec**2) >= x, "upper radical")
    return F(y,prec)


def upper(x):
    return -((-x * 10**12)//1)


def schatten():
    b = F(19,5)
    need((1 + 2 * root_up(2)) * root_up(F(1,27)) < 1 - 1/b,
         "dyadic 3/2 summability")
    need(b * (1+3*root_up(2))/2 < 10, "4/3 unitary telescope")
    need(F(7,2)**3 > 40 and 1+root_up(2)+F(7,2) < 6,
         "S4 interpolation")
    need(6**3 > 200, "S2 interpolation")
    E=10+F(1,6)+1+1
    need(E == F(73,6) and 2*(7*E+F(3,2)*F(15,2))/4+F(1,24) < 49,
         "third-degree remainder")
    for m in range(1,10001):
        L=m//2
        need(2*(L**2+(m-L)**2) == m**2+m%2, "dyadic square recurrence")
    return 10000


def all_pair_root_classes():
    # w(g'(x)+Yw)=0 mod R. Valuations v and l below represent every
    # pair: absorb the unit factors in w and divide by a unit.
    total = 0
    for exponent in range(1,6):
        R=7**exponent
        for v,l in product(range(exponent+1),repeat=2):
            c=7**v
            y=7**l
            classes={w%(R//c) for w in range(R) if w*(c+y*w)%R==0}
            need(0 in classes and len(classes)<=2, "quadratic two-ball split")
            total+=R
    return total


def finite_orbits(src, labels, checks):
    dom=src['DOM']
    D=3
    for n in range(2,60):
        N=7**n
        D=next(t for t in range(D,N,N//7) if t*t%N==2)
        if n not in (3,4,5,6,57,58,59):
            continue
        u=(3+2*D)%N
        par={}
        for w in labels:
            p=int(w in dom)
            P=N//7**p
            T=3*P//7
            a,b=src['split'](w,D,N)
            need(a%7**p==b%7**p==0, "content")
            a//=7**p
            b//=7**p
            need((a*b)%7!=0, "reduced norm must be a unit")
            need(pow(u,T,P)==1 and pow(u,T//3,P)!=1 and pow(u,T//7,P)!=1,
                 "primitive clock period")
            par[w]=(p,P,a,b)
        # Test actual roots and derivatives without dividing a zero divisor.
        # Simultaneous date shift scales the coordinates reciprocally;
        # these include long and wrap-around lags on each modulus.
        lags=sorted({0,1,2,4,7,13,20,21,3*N//49-1,3*N//49,3*N//7,
                     3*N*22//49-1,3*N*27//49-1})
        rot=[(pow(u,j,N),pow(u,-j,N)) for j in lags]
        for w,z in product(labels,repeat=2):
            p,P,a,b=par[w]
            q,R,x0,y0=par[z]
            if p>q:
                continue
            h=7**(q-p)
            A=a*b%P
            B=x0*y0%R
            for t,r in rot:
                x,y=x0*t%R,y0*r%R
                U,V=(a+h*x)%P,(b+h*y)%P
                need((A-U*V-h*h*B)%h==0, "target divisibility")
                g=((A-U*V-h*h*B)//h)%R
                need((V*x*x+g*x+B*U)%R==0, "root")
                need((2*V*x+g-b*x+a*y)%R==0, "derivative")
                checks['split_pair_substitutions']+=1
        if n>4:
            continue
        # Enumerate the anchor-date triangle support directly in the
        # original unsplit S-orbits; no use of the quadratic discriminant.
        Q=N//7
        def orbit(w):
            a,b=w[0]%Q,w[1]%Q
            T=3*Q//(49 if w in dom else 7)
            out=set()
            for _ in range(T):
                out.add((a,b))
                a,b=(3*a+4*b)%Q,(2*a+3*b)%Q
            need(len(out)==T and (a,b)==(w[0]%Q,w[1]%Q), "anchor periods")
            return out
        arcs={w:orbit(w) for w in labels}
        for w,z,y in product(labels,repeat=3):
            # Relabel only the support-counting problem to anchor a
            # dominant label where exactly one is present.
            ww,zz,yy=sorted((w,z,y),key=lambda b: b not in dom)
            k=sum(t in dom for t in (w,z,y))
            a,b=ww
            count=sum(((-a-x)%Q,(-b-u0)%Q) in arcs[yy] for x,u0 in arcs[zz])
            need(count**2 <= (4*Q,28*Q,0,4)[k], "triangle support")
            checks[f'triangle_content_{k}']+=1


def endpoint(src, labels):
    dom=src['DOM']
    prim=Counter(a*a+b*b for w,(a,b) in labels.items() if w not in dom)
    need(prim==Counter({25:12,100:10,10100:4,400:2,40400:2}), "raw moduli")
    b,c=F(251,1000),F(9,10)
    need(sum(root_up(t)*cnt for t,cnt in prim.items()) < src['DEN']*b,
         "primitive Wiener mass")
    need(sum(root_up(a*a+b0*b0) for w,(a,b0) in labels.items() if w in dom)
         ==src['DEN']*c, "dominant Wiener mass")
    K=F(6183,10**9)
    need(F(7**(3*59),10**160)<K*K<F(7**(3*60),10**160),
         "literal endpoint")
    need((3*27)**2 < 3*49**2, "rough clock square")
    def pair(x,y):
        return root_up(2*(1+x)*(F(5,6)+2*y))
    E=[]
    W=F(0)
    for s,Bs in zip(src['CLOCKS'],[62,68,74,80,86,93]):
        v=F(s,7)
        mN=F(3*s,49)
        z=mN*(b*b*pair(v,v)+2*b*c*pair(v,s)+c*c*pair(s,s))
        need(z<Bs, "subblock constant")
        cubic=mN*s*s/21*(b**3*root_up(F(1,7))+3*c*b*b+
                         49*c**3*root_up(F(1,7**59)))
        need(cubic<11, "cubic ratio; monotonicity after multiplying by kappa")
        e=11*K+49*60*Bs*Bs*K*K
        need(F('6.638')*mN*mN/2+e < 11, "trace deviation")
        err=F(2,7)*e+121*K*K
        need(err<F('.000298')<F('.00056')*mN*mN/2,"energy sign margin")
        E.append(upper(err))
        W+=src['weight'](s)*err
    need(len(E)==6 and W<F('.009') and F('-.01263')+W<F('-.00363'),
         "weighted sign threshold")
    # Verify the existing signed incomplete-lag envelopes; n=3 and n>=4.
    cos=src['cosine_bounds']()
    general=[src['envelope'](labels,s,cos) for s in src['CLOCKS']]
    N=343
    D=next(d for d in range(3,N,7) if d*d%N==2)
    u=3+2*D
    ab={w:src['split'](w,D,N) for w in labels}
    old_counts=Counter()
    orbits=src['direct_orbits'](labels,old_counts)
    lag=src['pairs'](labels,N//7,N,ab,u,orbits,{},old_counts)
    alias=[src['energy'](src['histogram'](labels,ab,lag,N,D,u,s,old_counts),s,cos)
           for s in src['CLOCKS']]
    for vals in (general,alias):
        need(src['certify'](vals)[1]<F('-.01263'), "weighted quadratic input")
        need(all(lo*hi>0 and min(abs(lo),abs(hi))>F('.00056')
                 for lo,hi in vals), "single-clock input")
    return dict(scaled_energy_errors=E,scaled_weighted_error=upper(W),
                scaled_net_change_upper=upper(F('-.01263')+W),
                scale=10**12)


def main():
    here=Path(__file__).resolve()
    companion=here.with_name('replay_native_partial_7power_quadrature.py')
    need(companion.is_file(),"missing TRACE-743 replay")
    src=runpy.run_path(str(companion))
    labels=src['symbol']()
    checks=Counter()
    checks['binary_split_tests']=schatten()
    checks['two_class_candidates']=all_pair_root_classes()
    finite_orbits(src,labels,checks)
    need(checks['split_pair_substitutions']==964*(13*7-2),"pair count")
    need(sum(checks[f'triangle_content_{j}'] for j in range(4))==2*32**3,
         "triangle count")
    result=endpoint(src,labels)
    print(json.dumps(dict(status="PASS",checks=checks,endpoint=result,
                          range_n=[3,59],clocks=list(src['CLOCKS']),
                          scope="Only the finite constants and arithmetic; not the analytic "
                                "Schatten proof or any fixed-strength limit.",
                          script=hashlib.sha256(here.read_bytes()).hexdigest(),
                          companion=hashlib.sha256(companion.read_bytes()).hexdigest()),
                     indent=2,sort_keys=True))

if __name__=='__main__':
    main()
