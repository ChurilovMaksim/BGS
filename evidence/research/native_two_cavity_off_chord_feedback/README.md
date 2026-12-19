# TRACE-851: off-chord feedback in two literal cavities

[Analytic proof](../../../mathematics/fixed-map/physical_native_two_cavity_off_chord_feedback.md).

Independent internal checks covered the rank/intensity identities, projection
frame for growing excluded offsets, stationary eigenbasis subtraction, radial
Parseval, and the distant quadratic identity including the rank-one
intersection correction. None of these bounds signs the full canonical band
or approximates the literal map by an ensemble.

Local finite control commands:
~~~sh
python -B computations/verification/replay_bgs_native_two_cavity_off_chord_exact.py
python -B -OO computations/verification/replay_bgs_native_two_cavity_off_chord_exact.py
~~~

Both modes output:
~~~text
two distinct rational cavities: 5 Schur identities; 8 exact offset and common-intensity controls
two strips: 150 stationary-stripped quadratic identities; 6 intersection identities
Finite algebra only; no native spectrum or asymptotic verification.
~~~

The controls are exact rational delay-line/coordinate algebra, not a native
large-dimension spectrum, a proof of the analytic estimate, or a Lean certificate.

SHA-256:
399d7890bd20fa29dd94185e13dc0f0890e3b100ca333eb26e3691c356455746  mathematics/fixed-map/physical_native_two_cavity_off_chord_feedback.md
e50af016b5134193d7e933b3c5aabf8a68c3a19260ef81bea5aad918898e8cbc  computations/verification/replay_bgs_native_two_cavity_off_chord_exact.py
