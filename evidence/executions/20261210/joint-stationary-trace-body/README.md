# Joint stationary trace bodies

The [joint origin proof](../../../../mathematics/fixed-map/coherent_joint_origin_realization.md)
and [transport and Toeplitz companion](../../../../mathematics/fixed-map/mixed_frequency_static_transport.md)
are independent of any physical fixed-map assumption. The replay checks
exact stable relation grids, exact phase action and coupling, harmonic
disks and Toeplitz minors, and numerical examples of finite count-repaired
spectra. Standard Python mode is required by the assertion guard.
The physical limit and the joint weak convergence are analytic arguments,
not outputs of the finite replay. Lean covers the finite harmonic disk
inequality, not stationary attainment.

```sh
python computations/verification/replay_coherent_joint_origin.py
python computations/verification/replay_mixed_trace_transport.py
cd formalization
lake env lean Bgs/BraggHarmonicMoments.lean
```
