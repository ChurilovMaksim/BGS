# Finite checks and independent scope review

**BGS-TRACE-989.** The [proof](../../../mathematics/fixed-map/native_hard_transverse_response.md)
establishes a fixed-sensor complex response estimate and conditional
transverse tests. The Herglotz kernel bound, phase-bin normalization, and
band-stop error were independently revisited. The work does not verify a
small transverse echo on the native map.

From the repository root:

```sh
python computations/verification/replay_native_hard_transverse_response.py
python -OO computations/verification/replay_native_hard_transverse_response.py
```

Both executions produced the committed [receipt](expected.jsonl).
Exact arithmetic over the field of order 277 checks 432 hard-product versus
Toeplitz factorizations, 323 complex-weighted Fejer energy identities including
repeated phases, and 323 triangular curvature identities. The fixtures are
finite algebra guards, not native dynamics or asymptotic evidence. The
analytic Herglotz, Poisson, and edge-envelope estimates are proved in the
maintained source, not certified by the fixtures.
