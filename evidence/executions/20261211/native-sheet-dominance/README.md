# Long physical principal channels: finite checks

The finite controls check exact native four-sheet phases, fixed native matrix responses, generalized modular covariance and register characters, and the abstract compatible-grid nonidentifiability construction. The general finite Choi matrix replay uses binary64 with structural tolerances; its values are not proof of any limit. The Lean guards check finite arithmetic rather than operator-norm estimates.

```sh
python computations/verification/replay_native_bloch_nonidentifiability.py
python computations/verification/replay_four_sheet_taylor.py
python computations/verification/replay_literal_four_choi.py
python computations/verification/replay_quarter_register_geometry.py
python computations/verification/replay_general_dirichlet_sheet.py
python computations/verification/replay_general_dirichlet_channel.py
cd formalization
lake env lean Bgs/FourSheetPrincipalGuard.lean
lake env lean Bgs/GeneralDirichletSheetGuard.lean
```
