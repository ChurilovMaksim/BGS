# TRACE-805: literal native three-letter asymmetry

[Maintained proof](../../../mathematics/fixed-map/physical_native_three_letter_chirality_reverse_pass.md) · [Exact verifier](../../../computations/verification/replay_native_three_letter_chirality.py).

Run in Python 3.12.16 on 16 December 2026 (before installation, at exact held verifier contents through stdin), and reproduce from the repository root afterwards:
\[
\begin{gathered}
\texttt{python computations/verification/replay\_native\_three\_letter\_chirality.py}\\
\texttt{python -OO computations/verification/replay\_native\_three\_letter\_chirality.py}.
\end{gathered}
\]
Source SHA-256: 9b1c5e40a3f254bf49fa41436302571c7f3a40ce5dc7bf208dd3d4a24a736a3b.
Both modes passed the explicit Fraction interval guards and their stdout was byte-identical (SHA-256 fc71ecb688104a0e9ac96e704e199fc76e737c51a084aa3e77734a77c379dd59):
```text
(0.001567790155076358, 0.001567790155076358) (0.00014047399789484166, 0.00014047399789484166)
```
Displayed pairs round interval endpoints; they are not the guards. The actual rational guards are \(0.00156778<\Im I<0.00156780\) and \(0.000140473<c_4<0.000140476\). The replay covers the Laurent recursion, rational cut/lift endpoints, Machin/trigonometric enclosures and the fourth coefficient only. It does not certify the holomorphic fifth remainder, Gibbs-LDP, full geometric deletion, Lean, or the BGS limit.

An independent analytic review checked the kick pullback recurrence, the four-sheet elimination, the exact clamp crossings and uniform Cauchy remainder, and the separated-time estimate with Hölder pads. A separate complex-arithmetic endpoint implementation recovered Im I = 0.0015677901550762447. No Lean certificate for this theorem is asserted.
