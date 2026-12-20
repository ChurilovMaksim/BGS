# Terminally twisted paired returns: exact replay and proof boundary

**BGS-TRACE-988.** The [proof](../../../mathematics/fixed-map/native_twisted_paired_returns.md)
uses independently checked Hardy estimates, Schur exit energy,
the weighted logarithmic rank comparison, and exact reflected lag
grouping for the full translated-edge mean square. This certificate
checks finite algebra independently in a rational two-state Gaussian
integer fixture; it does not calculate a native spectrum, certify the
asymptotic estimates, or bound the compressed covariance.

From the repository root, reproduce both original and optimizer
stripped output:
```sh
python computations/verification/replay_native_twisted_paired_returns.py
python -OO computations/verification/replay_native_twisted_paired_returns.py
```
Both exact outputs must equal [expected.jsonl](expected.jsonl). The first
line tests the exposed-term sign, marked cyclic root counting, Schur exit
norm energy, and broad determinant coefficients. The second explicitly
includes both signs of the original clocks, 333 zero-prefix pairs, and
2,116 arm factorizations; direct and grouped compressed differences are
identical and nonzero. No compiled Lean proof is claimed.
