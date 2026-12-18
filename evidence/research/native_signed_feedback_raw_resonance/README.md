# TRACE-848: signed linearization and raw resonance compensation

[Analytic proof](../../../mathematics/fixed-map/physical_native_feedback_linear_and_raw_resonance.md). Preimage: independently checked merged main `e62a9d6ecee5a3b6a5fc9dd196734ae98b838044` with tree `e1918ea49061a30e35137c2ce56b07115b42dd54`.

Independent internal audits covered the exact signed derivative and eigenangle Hessian, the log-depth cohomological conjugacy, nonnormal holomorphic comparison, the true Wiener feedback and positive pressure variance, and the raw angular estimate using committed TRACE-828 and TRACE-625. The arcs are selected contributions, not the unmasked sign. This is not a human referee report, a native computation or a Lean proof.

Finite synthetic algebra controls only:

~~~sh
python -B computations/verification/replay_bgs_native_signed_feedback_exact.py
python -B -OO computations/verification/replay_bgs_native_signed_feedback_exact.py
~~~

Identical output in both modes:

~~~text
signed trace derivative: 320/243; exact Hessian: -992/729
log-depth identity: 6 finite averaging depths
opposite raw carriers: 16 exact pair-Taylor controls
canonical right edge: 20 exact guards; prefactor 224/pi
Finite synthetic algebra only; no native run or limit.
~~~

The controls do not establish the analytic estimates or the original asymptotic.

Proof SHA-256: 988e9c3ab8adca300a75b080588ae1a557995b2c1ad3de921b1db349b8121f55

Replay SHA-256: d793c253a849d3d2d6485a2d15d3766e00fe155dcf2c2071375ef91428759a76
