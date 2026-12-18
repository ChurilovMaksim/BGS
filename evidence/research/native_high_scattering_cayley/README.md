# TRACE-845: actual high-scattering Cayley comparison

[Analytic proof](../../../mathematics/fixed-map/physical_native_fixed_tau_high_scattering_cayley.md). Preimage is the independently checked merged main commit fa4b1b98e4d616f6b3f29aa2fcd16672112ca419 with tree 09a71204461091e82a2b00d454a7a274f4b3c03b.

Independent internal review checked the exact centered finite/cover short moments and weighted low arcs; the low-block resolvent; the Schur unitary and Woodbury inverse; kernel-complement Cayley compression and endpoint conventions; the two positive radial kernel comparison; the discrete second-difference bound at the actual cusp; and the FM-008 multiplicity application. No external refereeing or Lean proof is claimed.

Run the exact standard-library controls:

~~~sh
python -B computations/verification/replay_bgs_native_high_scattering_cayley.py
python -B -OO computations/verification/replay_bgs_native_high_scattering_cayley.py
~~~

Expected in both modes:

~~~text
high-scattering replay: 6 rational unitary controls, 24 determinant/inverse comparisons, 36 half-arc inertia comparisons, 42 clock sums PASS
Scope: finite exact algebra/clock sums only; no native spectrum or fixed-map limit.
~~~

The six matrices are deterministic rational orthogonal controls, not native approximate spectra. The clock replay checks every odd N<=81 and N=1681; the analytic argument handles the original weights at the unchanged native 41-power tower. For its N=1 mod 4, the exact Riemann sum is (8/3)*(1-4/N^2+3/N^3), seen by pairing m with 3N-m and summing squares on the left half. No new native run or asymptotic BGS verification.

Proof SHA-256: 675af06fd0f062d0599847206c398eae3ec367dec0cc4087deaa15171a45961a

Replay SHA-256: 019e182692fb7723651c356239625392804ab3e7fa13b2f73419e94010030664
