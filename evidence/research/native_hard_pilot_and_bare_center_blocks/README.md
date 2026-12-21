# Finite checks of the center-block hard-opening calculation

**BGS-TRACE-990.** The maintained [proof](../../../mathematics/fixed-map/native_hard_pilot_and_bare_center_blocks.md)
separates the all-level bare decomposition and the finite literal \(N=41\)
result. The arithmetic proof and diagnostic were independently reviewed.

From the repository root, run
```sh
python computations/verification/replay_native_hard_pilot_and_bare_center_blocks.py
python -OO computations/verification/replay_native_hard_pilot_and_bare_center_blocks.py
```
The [receipt](expected.jsonl) is deterministic. The code chooses an exact
fixed-point Toeplitz candidate, checks its residual and the rational
root enclosures, compares the bare uniform block to the literal ordered
product over both embeddings modulo 83, and tests 28,800 conductor
congruences through \(N=41^{12}\). The original-coupling bound uses
the unsimplified physical clocks, not their residues modulo five.
No finite fixture controls the infinite-tower form factor.
