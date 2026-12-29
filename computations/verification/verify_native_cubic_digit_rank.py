"""Finite exact verification of the arithmetic extraction from the published tile/jet inputs."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
from argparse import ArgumentParser
from collections import Counter
from itertools import combinations_with_replacement
from math import comb, gcd
from pathlib import Path
import json
import re


def main():
    parser = ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    args = parser.parse_args()
    text = (args.root / "mathematics/fixed-map/physical_native_41_late_clock_gaussian_plateau.md").read_text()
    def row(name):
        match = re.search(r"^"+re.escape(name)+r"&([0-9&]+)",text,re.M)
        assert match is not None, name
        return [int(s) for s in match[1].split("&")]
    sm = list(zip(row("s_d"),row("m_d")))
    assert len(sm)==21
    cvals = {1+2*s+m for s,m in sm}
    assert cvals==set(range(16,24))
    assert {s for s,_ in sm}==set(range(8))
    # Integer finite-difference identities in all first-join digit rows;
    # keep the indicator masks of 0 and 40 before reducing modulo 41.
    def bracket_deriv(a,b):
        factor = {0:1,1:4,2:12,3:24,4:24}[b]
        return factor*((a**(4-b) if a>0 else 0)-((a+1)**(4-b) if a<40 else 0))
    assert bracket_deriv(1,2)-bracket_deriv(0,2)==-24
    for a in range(41):
        assert (bracket_deriv(a,2)+12*(2*a+1))%41==0
        assert (bracket_deriv(a,3)+24)%41==0
    count=Counter()
    for n in range(1,34):
        e=40*41**(n-1)
        powers=[41**j for j in range(1,n)]
        sets=[{2+s for s,m in sm}|{q+m+1 for q in powers for s,m in sm},
              {q+r-s for q,r in combinations_with_replacement(powers,2) for s in range(1,8)},
              {q+r+t-c for q,r,t in combinations_with_replacement(powers,3) for c in cvals}]
        assert [len(v) for v in sets]==[8*n,7*comb(n,2),8*comb(n+1,3)]
        allvals=set.union(*sets)
        assert len(allvals)==sum(len(v) for v in sets)
        for a in allvals:
            assert 0<a<e and a%41 and (e//gcd(e,a))%(41**(n-1))==0
            count["valuation_numerators"]+=1
        for q,r,t in combinations_with_replacement(powers,3):
            assert (q+r+t)//41<41**(n-1)
            for s,m in sm:
                v=q+r+t-3-2*s-m
                if t>r: assert v<2*t-2-s and q+r<=2*t//41
                if t==r and q<r: assert v<3*t-3-2*s-m
                if r>q: assert r-1+q-1-2*s-m < 2*r-2-2*s-m
                assert q-1-2*s-m<q-s
                assert 40-2*s>40-2*s-m and 80-7*s>40-2*s-m
                count["mixed_precision_and_endpoint_inequalities"]+=1
    print(json.dumps({"result":"PASS","counts":dict(sorted(count.items())),"source_table_rows":len(sm),
                      "range":"1<=n<=33","boundary":"No new numerical or formal proof of the inherited Jacobi gluing."},
                     sort_keys=True,indent=2))


if __name__=="__main__":
    main()
