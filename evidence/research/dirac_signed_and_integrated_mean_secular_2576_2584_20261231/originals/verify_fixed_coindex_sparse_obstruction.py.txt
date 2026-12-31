#!/usr/bin/env python3
"""Finite exact constituents of the fixed-coindex localization and positive strip obstruction."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction as Q
from itertools import product
from math import comb
import importlib.util
import json
from pathlib import Path


def toral():
    p=Path(__file__).with_name('verify_native_mixed_order_signed_constituents.py');s=importlib.util.spec_from_file_location('signed_base',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m


def run():
    z=toral(); blocks=cases=aff=binchecks=0; observed=set()
    for m in range(1,7):
        D,G=z.group(m); W={v:z.word(v,D,m) for v in G}
        for h in range(1,m+1):
            if m%h:continue
            a,b,c,d=z.matpower(h);k=m//h
            seen={}; ends={}
            # Fixed width h, every translate and physical time origin. For each decoded class use
            # the *specific* endpoint-residue bound 1,2,4, not the looser difference count 9.
            for v,w in W.items():
                x,y=v
                for o in range(m):
                    rx,ry=((a-1)*x+b*y)%D,(c*x+(d-1)*y)%D
                    key=(o,rx,ry,z.block(w,o,h))
                    seen[key]=seen.get(key,0)+1
                    cen=lambda t: t%D - (D if 2*(t%D)>=D else 0)
                    u1,u2=cen(a*x+b*y)-cen(x),cen(c*x+d*y)-cen(y)
                    assert (u1%D,u2%D)==(rx,ry) and -D<u1<D and -D<u2<D
                    before=ends.setdefault(key,set()); assert (u1,u2) not in before; before.add((u1,u2))
                    x,y=(3*x-4*y)%D,(-2*x+3*y)%D;blocks+=1
            for (_,rx,ry,_),n in seen.items():
                cap=(1+(rx!=0))*(1+(ry!=0));assert n<=cap;observed.add(cap);cases+=1
                if n>1:aff+=1
    assert observed=={1,2,4} and aff>0
    # Rational tilts w=2^-k or 3^-k; mass in the binomial shell and unconditional lower
    # bound via Chebyshev (independent of the source's stronger exponential Chernoff).
    for base,k,h in product((2,3),(1,2,3,4,5),(16,47,83,165,326)):
        x=Q(1,base**k);b=x/(1+x)
        weights=[Q(comb(h,j))*x**j for j in range(h+1)];tot=(1+x)**h
        assert sum(weights)==tot
        true=sum(w for j,w in enumerate(weights) if b*h/2<=j<=2*b*h)
        var=sum((j-b*h)**2*w/tot for j,w in enumerate(weights));assert var==h*b*(1-b)
        assert true/tot>=1-4*(1-b)/(b*h)
        assert all(j>0 for j,w in enumerate(weights) if b*h/2<=j<=2*b*h)
        binchecks+=4
    return dict(block_rows=blocks,endpoint_residue_capacity_checks=cases,affine_multi_point_cells=aff,all_possible_residue_capacity_bounds=sorted(observed),exact_binomial_shell_controls=binchecks,scope='finite toral group affine endpoints and rational binomial shell only')
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
