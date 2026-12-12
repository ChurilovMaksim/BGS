#!/usr/bin/env python3
"""Finite row-centered model for the all-equal lexicographic identity only."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from random import Random
import json


def main():
    rng=Random(519084)
    tests=wrong=0
    for m in range(17,58):
        for trial in range(3):
            # Each row has zero sum; nearest-neighbor and circle-seam contacts.
            w={}
            for i in range(m):
                a=rng.randrange(1,6)
                for k,v in [(1,a),(-1,a),(2,-a),(3,-a),(4,1),(-4,-1)]:
                    w[i,(i+k)%m]=v
            pairs=set(w)|{(j,i) for i,j in w}
            assert all(sum(w.get((i,j),0) for j in range(m))==0 for i in range(m))
            # For coincident integer minima, assign half mass in each direction
            # to mirror the tie-free identity for continuous independent minima.
            f=[sum(v*(2*(min(P)>t)+(min(P)==t)) for P,v in w.items()) for t in range(m)]
            assert sum(v*f[min(P)] for P,v in w.items())==0
            lex=sum(v*f[min(P)] for P,v in w.items() if P[0]<P[1])
            sym=sum((w.get((i,j),0)-w.get((j,i),0))*(1 if i<j else -1)*f[min(i,j)] for i,j in pairs)
            assert 4*lex==sym
            wrong+=int(lex!=0)
            for t in range(m):
                collar={i for i in range(m) if min(i,m-1-i,abs(i-t))<=4}
                assert 2*sum(v for (i,j),v in w.items() if i>t)==0
                assert all(i in collar or (2*(min(i,j)>t)+(min(i,j)==t))==2*(i>t) for i,j in w)
            tests+=1
    assert wrong>0
    print(json.dumps(dict(row_centered_lex_fixtures=tests,incorrect_exact_symmetry_rejections=wrong),sort_keys=True))


if __name__=="__main__":main()
