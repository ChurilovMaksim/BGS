# Original centered Dirichlet beams: finite checks

The replay receipts cover exact physical path-to-Weyl correspondence, dense literal small-matrix values and exact finite centered comparator weights. Lean checks selected modular identities, not the physical asymptotic estimate. The recorded transcripts are `weyl_dirichlet_scattering_lean.txt` and `centered_beam_boundary_lean.txt`.

```sh
python computations/verification/replay_weyl_dirichlet_scattering.py
python computations/verification/replay_literal_weyl_scattering.py
python computations/verification/replay_centered_beam_boundary.py
cd formalization
lake env lean Bgs/WeylDirichletScatteringGuard.lean
lake env lean Bgs/CenteredBeamBoundaryGuard.lean
```
