# Reproduction: grouped native first return and finite spectral gaps

[BGS-TRACE-832](../../../mathematics/fixed-map/physical_native_41_n33_grouped_first_return.md) · [BGS-TRACE-833](../../../mathematics/fixed-map/physical_native_41_n33_gaps_from_grouped_return.md) · [Hash receipt](receipt.json).

TRACE-832 sharpens the actual first-return lower bound using grouped conditional mode estimates. TRACE-833 gives an unconditional finite short-gap comparison and a conditional twelfth-return sign test. Independent review checked the native Weyl grouping, the two energy-gauge comparison and cut budget, the rational packing inequalities and weighted Cauchy. No Lean certificate or external referee report is asserted.

From the root run:

- `node computations/verification/replay_native_grouped_first_return_and_quadratic_budget.cjs`
- `node computations/verification/replay_native_n33_gap_packing_and_q12_from_q1_96415.cjs`

The replays perform exact integer and rational checks; neither diagonalizes the physical operator or numerically evaluates any physical return.
