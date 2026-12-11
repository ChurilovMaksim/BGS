# Second native position resonance pair: independent controls

Depends on the ordinary fixed model, the native analytic one-step position kernel/wide tube, exact HJ top coefficients and the dominant dihedral resonance proof. Analytic details and numerical bounds are kept separate from finite quantum evidence.

    python3 -B replay_subleading_graded_eigenpair.py
    python3 -B replay_literal_graded_pencil.py
    lean NativeSubleadingResonance.lean
    sha256sum -c SHA256SUMS

The first is Python standard-library exact Gaussian rational arithmetic: physical vertical-grade recursions, upper bounds for the whole column families, exact nonselfadjoint Schur complement, eigenvalue sign/discriminant, rational square-root and Machin pi enclosures, Riesz/Neumann constants. The second uses mpmath at 460 decimal digits to diagonalize the *four-dimensional graded classical coefficient pencil* with the literal scale ratio \(10^{-320}\); do not call it a diagonalization of the original quantum matrix at its unknown asymptotic onset. It also checks the noncommuting triangular-comparator identity and the extraction signs.

Lean 4.33.1/Std checks grade support, wide-tube Cauchy arithmetic, resolvent margin and interval separation only. No sorry. The two open integer statements may use standard axioms as recorded; the three closed arithmetic guards do not use axioms. The finite physical multiplicity tests carried out in the dominant resonance packet remain applicable. The result resolves a deflated sector at all diverging clocks, not the unweighted Floquet form factor.
