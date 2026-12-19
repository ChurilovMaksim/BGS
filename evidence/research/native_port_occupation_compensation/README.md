# TRACE-850: physical-clock occupation compensation

[Analytic proof](../../../mathematics/fixed-map/physical_native_port_occupation_compensation.md).
Fresh main preimage: f4dbea329931a3bfede07be51ab884b80614d53f.

Independent internal reviews checked the rooted BEST and physical-clock
normalizations, the conditional Jensen estimate, the Schur delay identity and
common-phase area formula at degenerate roots, rank-one interlacing including
wrapping arcs, and the Schatten-moment/Hölder extension. The proof uses
auxiliary changes of the port phases only to bound the exact occupation
projection, not to infer the spectrum at the physical phases.

The rational three-state delay-line control compares ordinary rooted
physical loops with port-clock words, tracking exact occupation coefficients
and the sign of the unequal-edge remainder. Local executions:

~~~sh
python -B computations/verification/replay_bgs_native_port_occupation_exact.py
python -B -OO computations/verification/replay_bgs_native_port_occupation_exact.py
~~~

Both modes output:

~~~text
physical clock: 231 port words; 35 exact occupation identities
negative unequal-edge residual clocks: 6 7 8 9 10
Finite rational delay-line control only; no native spectral run.
~~~

The control is not a native spectrum run, analytic proof certificate, or Lean
formalization. The limiting same-occupation energy and the distinct-occupation
interference in the original problem are not established.

Proof and verifier SHA-256:
34a67c06fca227d5b8b743e847352ca365b215da7fe7638457b2ac465fe17f11  mathematics/fixed-map/physical_native_port_occupation_compensation.md
07bfb584e7ba3f473f7912204bb3d6899cde9874f9c778bbea045aeec47595ee  computations/verification/replay_bgs_native_port_occupation_exact.py
