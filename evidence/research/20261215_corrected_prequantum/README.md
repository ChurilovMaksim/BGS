# TRACE-765–767: corrected physical trace and marked chord localization

15 December 2026. Internal checks independently reconstructed the
odd-character split and feedback algebra, the real anisotropic packet
and Gaussian core estimates, the band resolvent and exact graph trace,
the multiple-contour argument for raw marks, and the partial-trace
Ward estimate for fixed tests. The results keep the original map and
its fixed-strength kick. The corrected orbit phase is retained. The
crossed quartic is transferred and localized, but not evaluated; the
full form factor and its CUE comparison remain open.

## Finite algebraic verification

Run the following with both ordinary Python and Python with `-OO`.
The original and optimized stdout matched byte for byte
(Python 3.12.16; SymPy 1.14.0 for the first replay).

| Verifier | SHA-256 of source | SHA-256 of stdout |
|---|---|---|
| `computations/verification/replay_corrected_prequantum_feedback.py` | `0db26bfd8d369ce562abd01b76b39c7f8a332bf3da4b6f708527deb82130017f` | `716c9589668687e828aac66f514fd459c5bb89450f6f3462d78e950f1ebc65ce` |
| `computations/verification/replay_corrected_prequantum_marks.py` | `2b9ea590e76fa6c0e856d431c20e332d99c8362897257e0cdd9329d1b2df1b47` | `5038025955ff235090e85b25c74339e80ac18355507c0035a1739778bbc1b516` |

The first replay checks exact Riccati covariance, 15 moving-center
monomial identities, the full finite feedback polynomial, 15 bare
rates, the scalar phase at zero auxiliary jet, and four conjugate
Fourier rate pairs. It requires exact polynomial arithmetic, not
floating-point evaluation of the literal very small coupling.

The second replay checks 37,500 ordered Weyl exponents, 37,500
midpoint shifts, 150,000 raw reflected aliases, 3,750 deck/chord cases,
and the exact diagonal Hessian for the first 100 bare Pell powers.
The finite Weyl cases use moduli 3, 5, 7, 9, 15, and 21 with labels
and offsets in the integer square of radius two. No packet estimate,
analytic transfer estimate, orbit limit, or signed cancellation is
tested by these scripts.

The module `formalization/Bgs/NativePinnedCorrectedTraceGuard.lean`
(SHA-256 `55f1d1eb21c5de749c80bdb3deb24323dbf65aebde41f5233f90027bca9cadc6`)
compiled with Lean 4.33.1. It checks overlap removal, transport of an
ordered mark by similarity, factorization of a total-degree allocation,
and the jet-degree inequality. The full analytic argument is not
formalized; this was a direct build of the added module, not a local
rebuild of all formalization dependencies.

## Manuscript and registry

The canonical manuscript built locally with Tectonic 0.17.0, using
the pinned Pandoc 3.12.1 for source-synchronization gates. The PDF has
438 pages and SHA-256
`0d31e63d077b9a8663c39fb1bc2437d4ab2160c4c76d90ccfee04f4ffcbee5cd`;
the new paragraphs appear on PDF page 319. The builder reported no
forbidden warnings or changed TeX inputs. The strict manuscript
reference check found 685 labels and 265 references, with no unresolved
or duplicate labels. The metadata and scientific audits (830 claims),
repository structure and maintained text, generated views, frozen packet
check, and both historical source seals passed. All eight portable-seal
unit tests passed. These are local results, not a hosted CI run.
