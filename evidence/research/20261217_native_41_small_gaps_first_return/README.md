# Reproduction: literal Cartan return and short spectral gaps

[Proof](../../../mathematics/fixed-map/physical_native_41_n33_small_gaps_from_first_return.md) · [Scalar replay](../../../computations/verification/replay_native_41_n33_small_gaps_from_first_return.py) · [Hash receipt](receipt.json).

TRACE-825 is the finite dynamical input. It was not recomputed in this packet. The new deduction is the full-spectrum cyclic gap count and a single bounded local indicator, with a separate conditional subsequence statement. No diagonalization or sampling is performed.

Run `python -B computations/verification/replay_native_41_n33_small_gaps_from_first_return.py` and `python -B -OO computations/verification/replay_native_41_n33_small_gaps_from_first_return.py` from the root. Outputs are byte-identical. Exact fraction guards check the Taylor and Machin enclosures, disjoint-bin diameter, gap/pair thresholds, and indicator expectation margins. Independent internal checks used direct integer/rational comparisons before staging. There is no Lean or external referee certificate for this proof.
