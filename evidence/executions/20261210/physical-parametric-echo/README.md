# Native physical echo and signed word checks

The [Brownian echo theorem](../../../../mathematics/fixed-map/physical_parametric_echo_brownian.md)
and [signed correction](../../../../mathematics/fixed-map/physical_parametric_echo_signed_skew.md)
use the actual common native generator at nearby couplings. Exact Fourier
and clock arithmetic and 160-digit small matrices serve only as controls.
Lean checks five finite identities; it does not prove the full asymptotics.
```sh
OPENBLAS_NUM_THREADS=1 python -O computations/verification/replay_physical_parametric_echo.py
cd formalization
lake env lean Bgs/PhysicalParametricEchoGuard.lean
```
