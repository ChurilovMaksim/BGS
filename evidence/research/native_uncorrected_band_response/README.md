# TRACE-847: uncorrected physical orbit sum and spectral response

[Analytic proof](../../../mathematics/fixed-map/physical_native_uncorrected_orbit_spectral_response.md). Preimage: independently checked merged main `7630939cabb10767dcacaaaf567bdd5f1f360643` with tree `ca196af3b17d099a826ff6bf7f1eac468a8e248e`.

The independent internal audit covered the transverse Taylor parity, fixed readout gauge, finite-history Weyl error up to a sufficiently small multiple of log N, real symbol, Schur/log-determinant comparison, piecewise tent derivative, spectral-speed variance, and the stated occupation-tail implication. TRACE-765 and TRACE-778 supply the existing graph trace and scalar variation, not the new spectral identification. No human referee, new native sampling or Lean formalization is claimed.

Finite synthetic algebra controls only:

~~~sh
python -B computations/verification/replay_bgs_native_uncorrected_band_exact.py
python -B -OO computations/verification/replay_bgs_native_uncorrected_band_exact.py
~~~

Identical output in both modes:

~~~text
parity fixture coefficients: 448/13,22/3,981/256
similarity lengths: 6
nonnormal quadratic trace coefficients: 0,10,60,100,200,270,420,520,720,850,1100,1260
exact vanishing cloud traces: 120
~~~

The controls do not establish the analytic estimates or the original asymptotic.

Proof SHA-256: bc5dcf844b9737fee636af5e69a1cacba33aa6cd057f5d9a88deb21e5136a074

Replay SHA-256: ca4e69fe920a6dd15464abcded5ac1451328a3c2fc0baa40620acff2a07e18a9
