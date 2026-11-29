# Reproduced finite second-return certificate

These runs check one Pell modulus, with the literal fixed coupling. The
[proof](../../../mathematics/fixed-map/pell_u207_spherical_certificate_20261129.md)
explains the exact ordering and phase arithmetic, binary64 error budget,
and transfer to the finite spectrum. There is no bound here for growing
Pell index or for Heisenberg-scale powers.

From the repository root:

    node computations/verification/pell_u207_signed_order_replay.cjs
    node --max-old-space-size=3072 computations/verification/pell_u207_weyl_replay.cjs
    python computations/verification/pell_u207_spherical_rounding.py

| Replay | Coverage |
| --- | --- |
| [Ordered product output](signed_order_stdout.txt) | BigInt coefficient regrouping, sine and omitted-lag bounds, rational strict comparison. Decimal summaries of these exact comparisons are for readability. |
| [Weyl output](weyl_stdout.txt) | BigInt orbit labels, binary64 midpoint comparisons with nonfinite rejection, and exact Bernstein positivity. It is not interval arithmetic; the proof supplies an explicit error budget. |
| Outer arithmetic | Exact fractions test the numerical error budget, outward square-root bounds, and final trace and off-grid inequalities. It does not derive Weyl identities or replace the two preceding replays. |

The [Lean module](../../../formalization/Bgs/PellSphericalTransfer.lean)
was separately compiled with Lean 4.33.1 and Mathlib v4.33.1. The
[axiom inventory](lean_axioms.txt) concerns the abstract geometry and
rational endgame, not the JavaScript error budget or the pinned operator.
