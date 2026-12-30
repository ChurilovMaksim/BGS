if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite grid-mask and oscillatory-kernel controls, not native orbit simulation."""
import json
from itertools import product, combinations
from pathlib import Path
from math import pi
import cmath


def allowed(tup,d,ell):
    return all(min(abs(a-b),d-abs(a-b))>=ell for a,b in combinations(tup,2))


def grid_fixture(d,k,Q):
    ell=max(1,d//10)
    g=[(1,1j,-1,-1j)[j%4] for j in range(d)]
    cells=[min(Q-1,Q*j//d) for j in range(d)]
    blocksum=[sum(g[j] for j in range(d) if cells[j]==p) for p in range(Q)]
    csum={}
    flags={}
    counts={}
    direct=0j
    for tup in product(range(d),repeat=k):
        key=tuple(cells[j] for j in tup)
        yes=allowed(tup,d,ell)
        flags[key]=flags.get(key,0)|(1 if yes else 2)
        counts[key]=counts.get(key,0)+1
        z=1+0j
        for j in tup: z*=g[j]
        if yes:
            direct+=z
            csum[key]=csum.get(key,0j)+z
    factored=0j
    ambiguous=0
    for key,flag in flags.items():
        if flag==1:
            z=1+0j
            for b in key: z*=blocksum[b]
            assert z==csum[key]
            factored+=z
        elif flag==3:
            ambiguous+=counts[key]
    assert abs(direct-factored)<=ambiguous+1e-10
    # Finite check on the grid boundary estimate; not a proof of its constant.
    ambcells=sum(flag==3 for flag in flags.values())
    assert ambcells<=8*k*k*Q**(k-1)
    return {'d':d,'k':k,'Q':Q,'ambiguous_fraction':ambiguous/d**k,'normalized_direct_abs':abs(direct)/d**k}


def main():
    grid=[]
    for d in (24,48,72):
        for k in (2,3):
            for Q in (4,8,12):
                grid.append(grid_fixture(d,k,Q))
    # Endpoint nonstationary model q=1; each interval integral exactly elementary.
    oscill=[]
    for N in (41,1681,68921):
        for lam in (5,6):
            r=0
            L=1
            while L<N:
                L*=lam
                r+=1
            r+=4
            L*=lam**4
            for u in (-.03,-.02,.02,.03):
                c=u*(1-1/L)
                a,b=.005,.009
                val=(cmath.exp(2j*pi*N*c*b)-cmath.exp(2j*pi*N*c*a))/(2j*pi*N*c)
                assert abs(val)<=1/(pi*N*abs(c))+1e-15
                oscill.append({'N':N,'lambda':lam,'scaled_abs':N*abs(val)})
    out={'grid_case_count':len(grid),'oscillatory_case_count':len(oscill),'max_scaled_endpoint_integral':max(r['scaled_abs'] for r in oscill),'scope':'finite grid factorization and constant-density nonstationary models only','grid_cases':grid,'oscillatory_cases':oscill}
    print(json.dumps({k:v for k,v in out.items() if not k.endswith('_cases')},indent=2))


if __name__=='__main__':
    main()
