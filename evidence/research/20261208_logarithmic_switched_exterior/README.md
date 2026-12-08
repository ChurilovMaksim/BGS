# Logarithmic switched sectors: proof and finite replay

The [maintained proof](../../../mathematics/fixed-map/physical_logarithmic_switched_exterior_20261208.md) calculates two signed subclasses in the fixed-coupling odd-dimensional physical Weyl expansion. For times `1.9N≤m<2N` each positive subtotal is eventually at least `N^1.05`. The designated-long-block subclass has a disjoint, opposite-signed companion of the same size; this local cancellation leaves the total exterior undetermined.

Run from repository root:

```sh
python3 computations/verification/physical_logarithmic_switched_exterior_replay.py
```

The exact integer and rational replay checks 41,066 cyclic orders (with independent hook-sum evaluations for 49 sizes), 1,280 seeded clock layouts, 74,550 cyclic run starts, and rational bounds on the exponent margins. It does not evaluate quantum matrix elements numerically, certify the analytic fixed-coupling estimates, or prove the full pair law. No Lean theorem for this new analytic statement is claimed.
