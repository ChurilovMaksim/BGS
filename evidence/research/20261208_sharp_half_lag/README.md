# Exact arithmetic replay for the sharp disjoint half-return

The [analytic proof](../../../mathematics/fixed-map/physical_sharp_disjoint_half_lag_2026-12-08.md)
uses the [mixed-fibre companion](../../../mathematics/fixed-map/physical_sharp_disjoint_half_lag_transfer_2026-12-08.md).
It bounds one prescribed sharp two-window signed subtotal, not a union
over temporal positions or the full pair law.

Executed with CPython on 8 December 2026:

```sh
python3 computations/verification/physical_sharp_half_lag_replay.py
```

Result: **PASS**. The deterministic replay verifies 128 Pell grid and
relative-twist identities; 236 exact corner recurrences; 7,080 native
interior vertices; 35,400 interior vertices in repeated corners; and
42,180 interior vertices in the sampled reflected segments. All of
these checks use Python integers only. The reflected samples are fixed
by seed 20261208 and have independent terminal coordinates on the
specified rational mesh. Optimized Python is rejected before any check.

These are finite arithmetic and geometric checks. They neither implement
the physical mixed transfer nor certify its operator estimates, and they
are not a Lean formalization of the theorem.
