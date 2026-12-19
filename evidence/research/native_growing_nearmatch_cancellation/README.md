# TRACE-853: a growing native near-match sector

[Analytic proof](../../../mathematics/fixed-map/physical_native_growing_nearmatch_cancellation.md).

Independent internal checks covered the two-step singular-value gap,
complex mark neighborhood, the scalar resolvent correction, positive
mismatch extraction, clock Fourier estimates, and the overlap removal
that turns separate lag counts into a genuine union. The proof does not
evaluate the unmatched sector or make a full BGS claim.

Exact local replay:
~~~sh
python -B computations/verification/replay_bgs_native_growing_nearmatch_exact.py
python -B -OO computations/verification/replay_bgs_native_growing_nearmatch_exact.py
~~~

Both modes output:
~~~text
1295 exact marked physical-clock fugacity coefficients and partial sums
Finite rational control only; no native spectrum or signed asymptotic verification.
~~~

The checks are finite rational coefficient identities, not a physical
spectrum computation or a certificate for the long asymptotics.

SHA-256:
2986cf4c308180a1fba1ca376ce17a0266c825e8c724a3559b6685eb9fce20a9  mathematics/fixed-map/physical_native_growing_nearmatch_cancellation.md
717769464c69c80f9a9e826148edf9421ad4b7f978ffd09932cc71bc35bf2da0  computations/verification/replay_bgs_native_growing_nearmatch_exact.py
