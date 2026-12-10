# Replay of the literal Pell unit-mark energy and uniform susceptibility

This packet checks arithmetic in the [contact proof](../../../../mathematics/fixed-map/pell_centered_mark_contact.md),
[full-mask signed response](../../../../mathematics/fixed-map/pell_signed_full_band_edge_response.md),
and [uniform susceptibility](../../../../mathematics/fixed-map/pell_uniform_heisenberg_susceptibility.md).
All three replays below were run independently of the original exported outputs
under Python optimization; nonzero exit is a failed check.

~~~sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python -O computations/verification/replay_pell_centered_mark_contact.py --matrix
python -O computations/verification/replay_pell_signed_full_band_edge_response.py --matrix
python -O computations/verification/replay_pell_original_mask_gevrey.py
~~~

The contact replay includes 266,976 exact modular-return rows, independent
support and four-tuple calculations, and two small physical matrix checks.
The signed replay checks all 42 odd indices 23 through 105, with the
selection-rule proof giving a positive full-mask contrast at all 30 odd
indices 47 through 105. The optional matrix run checks seven actual finite
Weyl words at 211 decimal digits; this is a numerical orientation check,
not evidence of diagonalization in the giant Pell dimensions.

The original-mask replay evaluates a 65,537-point deterministic grid using
integer convolution, signed rational quadrature weights and analytic
derivative remainder guards. Interval predicates use rational arithmetic.
The accompanying analytic finite response bounds then give the displayed
scaled interval at index 83. The reference is the *central* energy with the
same Haar background, not the CUE prediction alone. The absolute effect
is tiny.

Lean 4.33.1 compiled the pinned existing Fourier-variance module and
the new PellMarkedResponse module; see lean.txt for printed axioms.
It verifies the exact coefficient, two mode exclusions, selected
dimensions, and all 30 integer far-clock guards. It does not formalize
the trace, matrix, quadrature or limiting arguments. The analytic
susceptibility theorem varies the coupling; no fixed positive coupling
asymptotic, universality, or counterexample to universality follows.
