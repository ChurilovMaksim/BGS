# Bounded and growing lag chronology tails

The proof concerns the original four-replica chronology and its hard mixed
terminal after the fixed endpoint projection. Fixed-lag contraction,
exact short-count factorization, the anisotropic Schur estimate and
diagonal transfer for the growing cutoff were independently checked.
The remaining chronological core and full form factor remain open.

From the repository root run
`python computations/verification/replay_native_bounded_lag_resolvent_tail.py`.
This finite replay checks both crossed block conventions, the invariant
complement, a partition of the signed inverse by marked lag count,
rational endpoint tail guards, and the anisotropic scalar inequalities.
Normal and `-OO` outputs match `expected.jsonl`. No machine proof of
the quantum limiting argument or Heisenberg asymptotic is claimed.
