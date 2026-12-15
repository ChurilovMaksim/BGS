# TRACE-762: killed cone and Heisenberg-band root subtotal

15 December 2026. The [maintained proof](../../../mathematics/fixed-map/physical_native_pinned_killed_cone.md)
gives the analytic statement. Independent proof review checked the exact
whole-step site-diagonal selector, the weighted cover cutoffs and cap
estimates from TRACE-752, the dilation arc bounds and long-window
normalizations. The signed one-ended subtotal is not an arbitrary
clock-dependent rooted mask and neither estimate removes all paths
ever visiting the selected set.

## Finite replay

Run `python computations/verification/replay_native_killed_weyl_cone.py`
and repeat with `python -OO`. The maintained script SHA-256 is
`5e28197f5409f1f32b43865d0b155318904a35b229aca70adc9e4af537f03aa4`.
The two output receipts matched byte for byte
(SHA-256 `6a93727b23d26170cd36648bb1e5bc7ae623d55a0f7499a207c0d53539e73db0`).
At 132 decimal digits, the literal fixed kick and odd dimensions
\(N=3,5,9\) verify physical site-pair and raw Weyl killed powers
through clock four, signed one-ended reconstruction, masked
two-ended pair sums at \((1,3),(2,2),(3,4)\), and squared
compression correlations. The largest arithmetic residual is
\(3.212\times10^{-132}\). At \(N=5,m=6\) the trace for root-only
deletion differs by 8 to displayed precision from repeated killing.
The exact ordered-path replay covers 1,681 retained no-wrap paths,
1,684 nonzero insertion factors and 35,040 bare cover nonreturns,
checks an allowed crossing inside the kick versus a deleted
whole-step endpoint, and includes a wrapped \(N=5\) countercheck
for the no-wrap scope. The replay is not evidence that finite
small dimensions are in the fixed-parameter asymptotic regime.

## Formal kernel

`formalization/Bgs/NativePinnedKilledConeGuard.lean`
(SHA-256 `f821aecc51ffcf79bca98b5f51936ca1d258705fff11c217c48116ce70345e70`)
compiled with Lean 4.33.1. It checks ordered weighted conjugation,
endpoint simplification and the capped power factorization in a
noncommutative ring. The contraction norms, dilation argument,
asymptotic rank and spectral estimates are not formalized there.

The selected root contribution is not the full killed trace,
the Schur remainder, or a proof of the form-factor comparison.

## Manuscript and registry

The independent local Tectonic 0.17.0 build produced 437 pages,
SHA-256 `97db9268aac3fb933c76d0e0970279e84b736eddf3a42028f9da02492f3eacab`.
The maintained build gate reported unchanged TeX inputs and
no overfull, citation, or cross-reference errors. The registry,
metadata self-test, canonical repository and text-byte audits passed.
These are packaging and consistency checks.
