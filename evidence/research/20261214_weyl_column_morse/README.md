# Literal Weyl-column spreading: 14 December 2026

The independent audit checked the ordinary midpoint signs, growing-mode
Hilbert--Schmidt Duhamel and trace aliases, the literal Morse
nondegeneracy and saddle, and the two-sided Fejér test. The additional
high-mode symbol argument uses a fixed short classical time rather than
long-time Egorov. None of the analytic steps are claimed formalized.

Run `python3 -B computations/verification/replay_native_weyl_column_morse.py`
and separately with `python3 -B -OO`. The finite replay checks exact
modular phases and rational derivative margins, not eigenspectra at
large \(N\tau\). Lean 4.33.1 checks rational harmonic sums, crest
margins, modular phase polynomials and elementary scale algebra in
`NativeWeylColumnMorseGuard.lean`.
