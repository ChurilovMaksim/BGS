# Parametric eigenphase transport replay

The [transport proof](../../../../mathematics/fixed-map/physical_parametric_eigenphase_transport.md)
concerns the native nearby coupling family. These controls check diagonal
even-moment contraction for four finite rational orthogonal bases, exact
large clustered configurations, and limited finite Lean convexity/counting.
No finite test establishes an asymptotic Gibbs limit or a reference pair law.

```sh
python -O computations/verification/replay_parametric_transport.py
cd formalization
lake env lean Bgs/ParametricEigenphaseTransportGuard.lean
```
