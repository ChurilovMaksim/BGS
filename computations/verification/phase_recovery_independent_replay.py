#!/usr/bin/env python3
"""Exact finite controls for consecutive form-factor recovery. Standard library only.

Uses explicit checks (active under python -O). No numerical spectral sampling,
polynomial elimination, or proof of the general valued-field theorem.
"""
from collections import Counter
from itertools import combinations_with_replacement
from hashlib import sha256
from pathlib import Path
import json
import platform
import time


def require(condition, label):
    if not condition:
        raise ArithmeticError(label)


def tilings_and_homometry():
    for n in range(2, 65):
        a, b = n // 2, n - n // 2
        g = a * b
        require(Counter((b*i-j) % g for i in range(a) for j in range(b))
                == dict.fromkeys(range(g), 1), f"nonuniform sharp tiling N={n}")
    x, y = (0, 1, 4, 6), (0, 1, 3, 7)
    def diff(seq):
        return Counter((a-b) % 12 for a in seq for b in seq)
    ideal = {r: (4 if r == 0 else 2 if r == 6 else 1) for r in range(12)}
    require(diff(x) == diff(y) == ideal, "homometric directed multiplicities")
    require(not any({(sg*i+t) % 12 for i in x} == set(y)
                    for sg in (-1, 1) for t in range(12)), "dihedral ambiguity control")
    return {"N_range": [2, 64], "sharp_cross_tilings": 63,
            "non_dihedral_homometric_exponents_mod_12": [list(x), list(y)],
            "all_time_F_m_for_this_unitary_example":
                "16 for 12|m; otherwise 3+(-1)^m"}


def cyclotomic_sweep():
    # z is a primitive 12th root; z^4=z^2-1. Coordinates below are integers.
    powers = []
    v = (1, 0, 0, 0)
    for _ in range(12):
        powers.append(v)
        a, b, c, d = v
        v = (-d, a, b+d, c)
    require(v == powers[0] and len(set(powers)) == 12, "cyclotomic basis")
    zero_masks = {}
    for size in range(1, 5):
        histogram = Counter()
        for seq in combinations_with_replacement(range(12), size):
            mask = 0
            for m in range(12):
                if all(sum(powers[(m*i) % 12][j] for i in seq) == 0
                       for j in range(4)):
                    mask |= 1 << m
            histogram[mask] += 1
        zero_masks[size] = histogram
    configurations = windows = compressed_windows = 0
    longest = {}
    for a, first_group in zero_masks.items():
        for b, second_group in zero_masks.items():
            n, g = a+b, (a+b)**2 // 4
            for ma, na in first_group.items():
                for mb, nb in second_group.items():
                    mask = ma | mb  # Product of the two exact power sums.
                    for start in range(12):
                        require(any(not (mask & 1 << ((start+j) % 12))
                                    for j in range(g)), f"escaped block at N={n}")
                        length = 0
                        while mask & 1 << ((start+length) % 12):
                            length += 1
                        longest[n] = max(longest.get(n, 0), length)
                        compressed_windows += 1
                    configurations += na*nb
                    windows += 12*na*nb
    require(configurations == 3308761 and windows == 39705132,
            "exhaustive counting regression")
    return {"circle_orders": [12], "nonzero_group_sizes_each": [1, 4],
            "configurations_with_multiplicity": configurations,
            "window_positions_with_multiplicity": windows,
            "distinct_pair_of_masks_and_start_checks": compressed_windows,
            "max_observed_zero_run_by_total_group_size": longest}


def local_norm_sweep():
    # z_i = sign_i p^e, e in {-1,0,1}; no poles in normalized power sums.
    # Reduction is computed directly in F_p for every m, so a nonzero residue
    # detects equality of the exact norm without approximating p-adic numbers.
    primes = (2, 3, 5, 7, 11)
    starts = (1, 2, 7, 13)
    atom = [(e, sign) for e in (-1, 0, 1) for sign in (-1, 1)]
    count, spread_windows = 0, 0
    for p in primes:
        for n in range(2, min(p, 7)+1):
            g = n*n//4
            for seq in combinations_with_replacement(atom, n):
                lo, hi = min(e for e, _ in seq), max(e for e, _ in seq)
                count += 1
                if lo == hi:
                    continue
                # Multiplying F_m by positive p^((hi-lo)m) gives the product
                # of the two integral sums below. Choices of sign of the max
                # and min normalizers are units and do not affect nonvanishing.
                a = [sg*(p**(e-lo)) % p for e, sg in seq]
                b = [sg*(p**(hi-e)) % p for e, sg in seq]
                attained = {}
                for start in starts:
                    for m in range(start, start+g):
                        if m not in attained:
                            am = sum(pow(w, m, p) for w in a) % p
                            bm = sum(pow(w, m, p) for w in b) % p
                            attained[m] = am*bm % p != 0
                    require(any(attained[m] for m in range(start, start+g)),
                            f"good-place equality p={p}, N={n}, M={start}")
                    spread_windows += 1
    # In bad characteristic p one p-fold copy of T and the rest at 1
    # has constant Laurent factors for every exponent despite arbitrary T.
    bad = 0
    for p in primes:
        for n in range(p+1, p+5):
            r = n-p
            require((p*p+r*r) % p == r*r % p and (p*r) % p == 0,
                    "characteristic-p invisible cluster")
            bad += 1
    return {"good_primes": list(primes), "N_range_at_each_p": "2..min(p,7)",
            "starts": list(starts), "rational_multisets": count,
            "strict_spread_windows_checked": spread_windows,
            "small_characteristic_Laurent_coefficient_controls": bad}


def main():
    start = time.monotonic()
    report = {"scope": "finite exact controls, not proofs of universal recovery or quantum statistics",
              "tilings_and_homometry": tilings_and_homometry(),
              "normalized_power_sum_sweep": cyclotomic_sweep(),
              "nonarchimedean_sweep": local_norm_sweep()}
    report["elapsed_seconds"] = round(time.monotonic()-start, 4)
    report["python"] = platform.python_version()
    report["self_sha256"] = sha256(Path(__file__).read_bytes()).hexdigest()
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
