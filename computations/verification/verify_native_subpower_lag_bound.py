#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from fractions import Fraction
import json

def main():
    cases=0
    for r in range(0,40):
        for h in range(1,151):
            # exact geometric correlation envelope with R=2^r and exp(-gamma)=1/2
            seq=[min(Fraction(1),Fraction(2**(4*r),2**d)) for d in range(h)]
            variance=(h+2*sum((h-d)*seq[d] for d in range(1,h)))/h**2
            assert variance<=Fraction(2*(4*r+2),h)
            assert variance<=1
            cases+=1
    print(json.dumps({'status':'PASS','exact_geometric_lag_controls':cases}))
if __name__=='__main__':
    main()
