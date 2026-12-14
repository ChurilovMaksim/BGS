# Physical terminal screens and balanced Weyl defects

TRACE-738 applies the fixed-insertion sampling estimate to the signed amplitude on the full physical band, with clock-independent charge tests. TRACE-739 uses an exact Weyl factor of the physical word and does not replace the translated ordered product by the bare map. Neither source asserts a bound on the unmarked variance or a limit theorem for the remaining sum.

## Checks on 14 December 2026

All six Python replays below passed both normally and with `-OO` (Python 3.12.16; one thread for BLAS and OpenMP). The three numerical replays use mpmath; the other three use exact integers or rationals. Run from the repository root with `python PATH` and `python -OO PATH`. The scripts take no input and have fixed finite ranges. The literal matrix helper is the existing cyclic Heisenberg replay. The guard was checked directly with Lean 4.33.1 from the repository root using `lean formalization/Bgs/NativeTerminalDefectGuard.lean`, not a full Lake build.

| Check | Result | Boundary |
| --- | --- | --- |
| Balanced stars | 26,670 intersections | Exact order-seven character in the field of 29 elements; inclusion-exclusion and star release |
| Terminal response | 1,046 quotients, 3,528 response rows | Exact rational Hessian models at the incidence margins; not an evaluation of all physical Hessians |
| Tied two-terminal selector, 145 digits | N = 5, 7, 9; largest observed normalized HS residual below 1.41e-147 | Literal paths with a common internal root versus the double character sum; also checks the interval Young bound |
| Integer defect | 3,234 shapes, 14 mirror cases, 780 finite fibre checks | All anchored patterns at spans 3 through 9; full balanced fibres at spans through 6 for N = 5, 9, 15 |
| Translated kick word, 145 digits | 20 assignments at N = 5, 7, 9, 15; largest observed Frobenius residual below 1.38e-144 | Includes modular Egorov and the exact mirror zero-defect assignment. Its traceless Frobenius norm exceeds 1e-82 at 5, 9, 15; at 7 the frequency-seven grid makes the kick scalar. Numerical diagnostics only. |
| Affine duality, 145 digits | 18 complex weighted kernels at N = 3, 5, 9; maximum observed Frobenius residual below 1e-146 | Direct balanced matrix words versus shifted path equalities with a nontrivial site character and two-dimensional Parseval, including mirror and tied patterns |
| Lean guard | Compiled directly | Cleared incidence and maximum-coordinate inequalities, squared norm exponents and affine shifts, Weyl product and Egorov polynomial identities, star sums and integer mirror cancellation. Not the analytic estimates. |

## Source SHA-256

```text
457b633dad35daa251895b4b85856b04a9f5ed44eee639a2e60e6ef945df8b4c  computations/verification/replay_native_rank3_high_charge_screen_exact.py
fb830acc8204d42055ddf4ce32fb57f5f731a26ed393b03e2cf1bfce435ec333  computations/verification/replay_native_rank3_terminal_ttstar_exact.py
7a83e46020f48e4a9d0f49b90cd44cb5df8af2cc1cbc3e70d1bbe9b7160d65b0  computations/verification/replay_native_rank3_tied_terminal_screen_physical.py
c2ab287196b7ac5aaed20bd94bea43d82d569c5f7296946828639b49fa5048e3  computations/verification/replay_native_rank3_balanced_weyl_defect_exact.py
14606a9147743276dfd45c07baead2d7816748361934c4a3843bcdd428cd310f  computations/verification/replay_native_rank3_translated_kick_word.py
fdba810d0854329c32166f114ecfaa57d787e780a58744c2ee4f7984b7aeba56  computations/verification/replay_native_rank3_affine_defect_duality.py
60164eb9c5d5a32a871b4413b51a2cc06602fe3dcc7907feedd4727e71b1e36b  formalization/Bgs/NativeTerminalDefectGuard.lean
b26cd483f14f5fdd8db36f484c24549a2a923f547bcdd10244dde63205d76755  computations/verification/replay_native_cyclic_heisenberg_physical.py
```
