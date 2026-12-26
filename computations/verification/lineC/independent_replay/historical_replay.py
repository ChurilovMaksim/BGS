"""TRACE-147. Exact signed coefficient comparison and small-prime field scan.
Build the adjacent engine first. replay_inrepo.py checks raw provenance.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import pickle
import re
from sym import evaluate, run_engine, legendre

HERE = Path(__file__).resolve().parent


class Table(pickle.Unpickler):
    def find_class(self, module, name):
        if (module, name) == ('fractions', 'Fraction'):
            return F
        raise ValueError((module, name))


def coefficients(m):
    name = 'symbolic_m1_7.log' if m < 8 else ('engine_m%d.log' % m if m <= 10 else 'engine_m%d_def2.log' % m)
    lines = (HERE.parent / 'data' / name).read_text()
    block = lines.split(f"m={m}", 1)[1].split("\n", 1)[1].split("m=")[0].split("decomposition")[0]
    for line in block.splitlines():
        if not line.strip():
            continue
        match = re.fullmatch(r'\s*p\^\s*(\S+)\s+(eps\*)?\s*\(\s*(-?\d+)/p\)\s*:\s*(\S+)\s*', line)
        if not match:
            raise ValueError(line)
        power, eps, disc, coeff = match.groups()
        k = -2*F(power)
        assert k.denominator == 1 and k % 2 == bool(eps)
        yield int(k), int(disc), F(coeff)


def compare(m):
    limit = 2*m if m <= 10 else 5
    folder = HERE.parents[3] / 'evidence/executions/20261029/lineC-random-phase/independent_replay'
    with (folder / f'sym_m{m}_k{limit}.pkl').open('rb') as f:
        raw, _ = Table(f).load()
    observed, expected = defaultdict(F), defaultdict(F)
    for (k,r,d), c in raw.items():
        if k <= limit:
            assert k % 2 == r % 2
            observed[k,d*(-1)**(r//2)] += c
    for k,d,c in coefficients(m):
        if k <= limit:
            expected[k,d] += c
    def clean(t):
        return {key:v for key,v in t.items() if v}
    assert clean(observed) == clean(expected), (m, clean(observed), clean(expected))
    print(m, limit, len(clean(expected)), 'signed coefficients agree')


def small(m, exceptions):
    primes = [p for p in range(3,258,2) if all(p % i for i in range(2,p) if i*i<=p)]
    bad = []
    for p in primes:
        got = evaluate(run_engine(m,p,2*m,nth=2),p,symbolic=False)
        v = [F(),F()]
        for k,d,c in coefficients(m):
            v[k%2] += c*legendre(d,p)/p**((k+1)//2)
        assert p%4 == 1 or v[1] == 0
        if got != tuple(v):
            bad.append(p)
    assert bad == exceptions, (m,bad)
    print(m,len(primes),'odd primes, expected exceptions',bad)


if __name__ == '__main__':
    for m in range(3,13):
        compare(m)
    for m,ex in enumerate(([],[],[5],[3,5],[3,5],[3,5,7,13,17]),3):
        small(m,ex)
