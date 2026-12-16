# TRACE-806: rare scalar clocks on five finite powers of 41

[Maintained proof](../../../mathematics/fixed-map/physical_native_41power_double_abel.md).

From the repository root run `python computations/verification/replay_rare_scalar_cartan.py`, again with `-OO`, and `python -OO computations/verification/replay_split_collision_small.py`. The finite dimension and canonical comparison guards use integer and Fraction arithmetic without numerical approximation. The two main runs were byte-identical. An independent BigInt implementation checked the nine endpoint inequalities, native norm bounds and exact weights.

The second verifier checks the split-label collision polynomial on 36 small modular examples with 12 nontrivial collision decks. Those are not simulations of the full physical dimensions. The local count and full ordered-product bound are analytic. No Lean certificate or infinite BGS comparison is asserted.
