# Two-anchor shell: finite verification record

The [proof](../../../mathematics/fixed-map/physical_two_anchor_shell_pointwise_form_factor_20261208.md) interprets the original unmarked form factor as the signed contribution of a single longest-prefix shell. Its analytic estimates use the separately proved fixed-kick matched-channel and collision-energy bounds.

Run from repository root with Python 3.10+ and assertions enabled:

```sh
python3 computations/verification/physical_two_anchor_shell_replay.py
```

* All 1,989,371 relative target placements for two adjacent nonempty source blocks at clocks of length 6–63 are checked directly by cyclic bit masks (including zero free tail). For every one of 307,516 partial-overlap lengths the only two starts are the asserted ones.
* For every binary word pair at lengths 5–7, the nested union difference is compared with an independently computed maximum prefix at 80,896 adjacent admissible finite parameters of the combinatorial test. The small test uses its own one-mismatch exterior and does not model the asymptotic threshold.
* Over three quadratic fields over primes 1019, 1031 and 1063, exact two-by-two matrix arithmetic verifies the depolarizing twirl on all matrix units and 6,750 forward/wrapped residual identities, including zero tail and noncommuting matrices. 1,764 expected results are nonreal, so conjugation is not vacuous.

These counts certify the finite identities tested, not the physical estimates or the BGS pair law.
