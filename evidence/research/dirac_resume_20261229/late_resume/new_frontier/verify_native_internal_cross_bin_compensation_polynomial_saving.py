if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
"""Finite growing-grid boundary and normalization controls; not native orbit simulation."""
import json
from pathlib import Path
from fractions import Fraction
from math import comb


def cyclic_abs(x,d):
    x=abs(x)
    return min(x,d-x)


def main():
    rows=[]
    for n in range(1,6):
        N=41**n
        Q=1
        while (Q+1)**3<=N:
            Q+=1
        for d in (N+17,3*N//2):
            intervals=[((i*d+Q-1)//Q,((i+1)*d+Q-1)//Q-1) for i in range(Q)]
            assert sum(b-a+1 for a,b in intervals)==d
            assert max(b-a+1 for a,b in intervals)<=d//Q+1
            for ell in (max(1,d//10),max(1,d//37)):
                amb=0
                for a,b in intervals:
                    for c,e in intervals:
                        lo,hi=a-e,b-c
                        mn=0 if lo<=0<=hi else min(cyclic_abs(lo,d),cyclic_abs(hi,d))
                        mx=max(cyclic_abs(lo,d),cyclic_abs(hi,d))
                        if lo<=d//2<=hi or lo<=-(d//2)<=hi:
                            mx=d//2
                        amb+=mn<ell<=mx
                assert amb<=8*Q
                for k in (2,3,4,5):
                    upper=Fraction(comb(k,2)*amb*Q**(k-2)*(d//Q+1)**k,d**k)
                    assert upper<=Fraction(80*k*k,Q)
                rows.append({'N':N,'d':d,'Q':Q,'ell':ell,'ambiguous_pairs':amb,'ambiguous_per_Q':amb/Q})
    out={'case_count':len(rows),'max_ambiguous_pairs_per_Q':max(r['ambiguous_per_Q'] for r in rows),'scope':'finite exact growing-grid boundary arithmetic only','cases':rows}
    Path(__file__).with_name('internal_cross_bin_compensation_polynomial_saving_finite.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='cases'},indent=2))


if __name__=='__main__':
    main()
