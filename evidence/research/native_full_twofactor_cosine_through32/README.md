# Finite audit of the final two-factor signed clock layer

The maintained verifier is
`computations/verification/replay_native_full_twofactor_cosine_through32.py`.
Run with standard Python 3.13 in both normal and `-OO` mode and compare
with this packet's `expected.jsonl`. Both modes were replayed independently
and matched byte for byte (SHA-256
`095bebedcb877c1e080390d3ca835d75cfa377681454e7515e3ce56e1dd28c31`).
No floating point, sampled physical clocks, or matrix diagonalization is used.

The exact replay checks the Pell valuation onset, true terminal anchors
and stencil, Taylor-polynomial grid margin, literal hard spectral
compression bounds, and the three strict ceilings. The analytic
conductor factorization and cosine majorant are in the proof note;
the verifier is a finite guard, not a Lean certificate or a claim
about the full time/word-order sum.
