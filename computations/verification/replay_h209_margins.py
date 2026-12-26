"""TRACE-363, exact arithmetic on the four h209 carry sectors.

Supply the regenerated data directory, or regenerate the finite carry matrices
from the maintained exact coefficient generator in an isolated temporary directory.
Compare every regenerated edge by recovering the digit from its endpoints,
and bound the trace from the recorded diagonal sums. This program does not
power the matrices or prove the half-lattice identity. The separate guarded
integer replay checks the powers. Only k=209 at the literal coupling.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

import hashlib
import json
import sys
import shutil
import subprocess
from tempfile import TemporaryDirectory
from fractions import Fraction as F
from math import ceil, factorial
from pathlib import Path

K, Q = 209, 2**61
DATA = Path(__file__).parent / "bgs_f_november" / "research" / "data"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(directory):
    # h_{k+2}=2h_{k+1}+h_k. The two seeds are h_0=h_1=1.
    n, nxt = 1, 1
    for _ in range(K):
        n, nxt = nxt, n + 2*nxt
    info = json.loads((DATA / "bounds.json").read_text())
    assert n == int(info["N"]) and n % 2 == 1
    digits = {(a,b): (x,y) for a,b,x,y in json.loads((DATA / "digits.json").read_text())}
    assert len(digits) == 693 and sum(abs(x)+abs(y) for x,y in digits.values()) < 2*Q
    assert all(abs(a) <= 16 and abs(b) <= 144 for a,b in digits)
    # The discarded l1 mass is provided by the Taylor coefficient generation.
    budget = json.loads((DATA / "error_budget.json").read_text())
    discarded = F(budget["discarded_digits"]["exact"])
    assert 0 <= discarded < F(5543,10**13)
    x, norm = F(500136142312,10**12), F(1186,1000)
    assert x*norm < F(3,5)  # majorize the full phase series by 1/(1-3/5)
    eps = (abs(x-F(n,10**80))*norm + 2*(x*norm)**17/factorial(17)
           + F(18*4*120*3,n) + discarded + F(len(digits),Q))
    assert eps < F(5546,10**13)
    radius = max(abs(a)+F(1415,1000)*abs(b) for a,b in digits)
    u, v = radius/F(482,100), radius/F(828,1000)
    r = ceil(u+v)+1
    assert r == 118 and F(1414,1000)**2 < 2 < F(1415,1000)**2
    # Schur loss from exp(2 pi i t/(4N)); both row and column sums use |z|_1<2.
    phase = F(4*(16*5+144*7)*r,n)
    assert phase < F(1,10**70)
    sizes, sectors = [], {}
    re = im = 0
    for lab in ("00","01","10","11"):
        states = [(a,b) for a in range(-r,r+1) for b in range(-r,r+1)
                  if a%2 == int(lab[0]) and b%2 == int(lab[1])
                  and abs(1000*a+1414*b) <= ceil(2000*u)+r
                  and abs(1000*a-1414*b) <= ceil(2000*v)+r]
        size = len(states)
        sizes.append(size)
        # Reverse enumeration by target. S^{-1}=[[3,-4],[-2,3]].
        domain = set(states)
        count = sum((3*(a-2*i)-4*(b-2*j),3*(b-2*j)-2*(a-2*i)) in domain
                    for a,b in states for i,j in digits)
        path = directory / f"H{lab}.txt"
        seen = set()
        with path.open() as f:
            assert int(next(f)) == size
            for line in f:
                row,col,p,q = map(int,line.split())
                assert 0 <= row < size and 0 <= col < size
                assert (row,col) not in seen
                seen.add((row,col))
                a,b = states[row]
                c,d = states[col]
                i,j = (a-3*c-4*d)//2, (b-2*c-3*d)//2
                # omega(d,2Sc) = omega(d,2c') by alternation.
                z,w = digits[i,j]
                for _ in range((-n*(i*b-j*a))%4):
                    z,w = -w,z
                assert (p,q) == (z,w)
        assert count == len(seen)
        diag = DATA / f"diag{lab}.txt"
        for line in diag.read_text().splitlines():
            p,q = map(int,line.split())
            re += p
            im += q
        sectors[lab] = dict(dimension=size, edges=count, matrix_sha256=digest(path),
                            diagonal_sha256=digest(diag))
    assert sizes == [2399,2396,2398,2396]
    assert (re,im) == (42155281424489,2359315878140)
    eta = F(10*max(sizes),Q)
    growth = 1/(1-2*K*(eps+eta))
    assert 1 < growth < F(1000001,10**6)
    assert growth**2*Q**2 + Q//2 < 2**127
    err = growth*(K*eps + K*sum(sizes)*phase + sum(F(K*10*d*d,Q) for d in sizes))
    assert 0 < err < F(1368,10**10)
    c = F(18173,10**9)
    assert F(re*re+im*im,Q*Q) > (c+err)**2
    t = 10**6
    sinc = 1-F(4*K*t,n)**2/6
    assert sinc > 0 and c*sinc**2/2-F(1,4*t) > F(883,10**8)
    assert (1-F(2*K*t,n))*c*c-F(1,4*t*t) > F(329,10**12)
    assert c*c-F(K,n) > F(330,10**12)
    return dict(sectors=sectors, center=[re,im,Q], error_lt="1.368e-7",
                modulus_gt="1.8173e-5", triangular_gap_gt="8.83e-6",
                abel_gap_gt="3.29e-10", signed_gap_gt="3.30e-10")


def regenerate_and_check():
    """Workspace mode: build the exact edge matrices without mutating sources."""
    generator = DATA.parent / "coefficients.py"
    with TemporaryDirectory(prefix="bgs-h209-margins-") as directory:
        stage = Path(directory)
        staged_generator = stage / generator.name
        shutil.copyfile(generator, staged_generator)
        subprocess.run([sys.executable, str(staged_generator)], cwd=stage, check=True)
        generated = stage / "data"
        # Require the independently regenerated coefficient and error data to
        # match the recorded exact inputs before checking every generated edge.
        for name in ("digits.json", "bounds.json", "error_budget.json"):
            if (generated / name).read_bytes() != (DATA / name).read_bytes():
                raise RuntimeError(f"Exact regeneration changed {name}")
        return check(generated)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        result = regenerate_and_check()
    elif len(sys.argv) == 2:
        result = check(Path(sys.argv[1]))
    else:
        raise SystemExit("Supply at most one regenerated matrix directory")
    print(json.dumps(result, indent=2))
