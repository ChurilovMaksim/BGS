# Complete finite literal logarithmic prefix through isolated levels 30–32

This is an independent strengthening of TRACE1848 (all original short prefix clocks, not the squared-tent raw statistic or a selected contact band). See `mathematics/fixed-map/native_finite_harmonic_prefix_through32.md` for the full analytic derivation. No native asymptotic condition or new Lean proof.

Strict enclosures for P_N(U)/N:
- n30 (13.338930599090,13.338930599206)
- n31 (13.338930561728,13.338939685110)
- n32 (13.337174310083,14.137808192485)

Independent exact rational trapezoid/log/Faulhaber and directed Arb digamma/Newton comparisons, including all native nontrivial bare layers in the lower and all ordered gaps and all clocks in the upper. All upper endpoints coincide, conservative rational lower endpoints are at most 10^-12 below Arb lower endpoints. Both normal and optimized outputs byte-match in each implementation. 195 exact small harmonic/Laurent controls, 47,260 exact finite occupancy cases, 900 weighted Abel summation tests, 124 shifted-ray tests, three literal/gauge negative controls.

Run from this directory in a repository checkout containing the three prior sealed cycle35/36/37 archives and the exact historical Git baseline listed in `prefix/source-scope-hashes.json`:

```sh
sha256sum -c SHA256SUMS
python prefix/prefix_rational.py | diff -u outputs/prefix-rational.json -
python -O prefix/prefix_rational.py | diff -u outputs/prefix-rational_O.json -
python prefix/prefix_arb.py --bits 256 | diff -u outputs/prefix-arb256.json -
python -O prefix/prefix_arb.py --bits 384 | diff -u outputs/prefix-arb384_O.json -
python prefix/verify_prefix.py --repo /path/to/BGS | diff -u outputs/prefix-controls.json -
python -O prefix/verify_prefix.py --repo /path/to/BGS | diff -u outputs/prefix-controls_O.json -
```

Arb environment: python-flint==0.8.0. The controls require all historical archived dependencies and their exact members, and the exact new cycle37 proof file; if missing or modified they fail. Inputs were copied byte-for-byte from the cycle37 sealed raw package. No scratch paths. The historical manifest and proof hashes are read from Git; the root integration should preserve the exact cycle37 proof bytes.
