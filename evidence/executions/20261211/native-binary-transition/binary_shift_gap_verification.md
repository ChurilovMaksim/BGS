# Verification map: native optimized binary gap witness

**What is tested.** Phase transition of the actual fixed Floquet spectrum
after the explicit midpoint binary coordinate mask and four-site shift.
This is not an unweighted spacing/form-factor test. All-N first harmonic
and the universal half-circle bounds are direct finite physical estimates,
not extrapolations from small dimensions. The separate analytic-density
and density-one eigenstate conclusions use the physical mixing/marked-gap
proof as explicitly cited.

1. `python3 replay_binary_shift_exact.py` → `binary_shift_exact_receipt.json`.
   176 native phase-mask cases, 188,720 exact quadratic doubled terms,
   28,590 signed action identities, 149 exclusions of higher continuum
   lags, and 33,198 small finite-alphabet tests of the continuum-phase
   optimum. Exact integer group rings compare the *original* coordinate
   kernel with the independent Fourier-mask product. The optimizer proof
   itself covers arbitrary phases, not only the listed finite alphabets.
2. `python3 replay_binary_shift_literal.py` →
   `binary_shift_literal_receipt.json` (~6 s; mpmath at 165 digits).
   Compare the actual unmodified $U_N$ and exact placement of the binary
   shift at $N=3,5,7,9,13,17,25$, at the literal $10^{-80}$ and at the
   separate stress pin $.037$. Compare the spectral character and
   independent commutator trace norm; explicitly resolve the exact
   $N=7$ scalar-kick spectral blocks (ranks 2,2,3) and all nine small
   signed lag tests without separating a fictitious split degeneracy.
3. `python3 certify_binary_half_circle.py` →
   `certified_binary_half_circle.json` (stdlib, exact rational bounds).
   Uses alternating Machin arctangents, outward trigonometric Taylor
   bounds and integer-square-root/Pell arithmetic. Checks universal
   $N\ge4\cdot10^{16}$ and $N\ge10^{73}$ enclosures and the complete
   small $N=5,41$ bare centers, with additional rigorous literal errors
   reported separately. No high-dimensional matrix or numerical sine
   evaluation enters these certificates.
4. `OPENBLAS_NUM_THREADS=1 python3 replay_binary_minorant.py` →
   `binary_minorant_receipt.json` (mpmath/NumPy/SciPy). Independently
   reconstruct the actual Hermite polynomials at orders up to 23, check
   their one-sided bounds and weighted Gauss means, and compare the
   two small bare centers with dense complete five- and 41-dimensional
   unitary Schur decompositions. Polynomial sampling and binary64 Schur
   decomposition provide secondary checks, not the proof of (1).
5. `lean BinaryShiftGapGuard.lean` (Lean 4.33.1) →
   `binary_shift_gap_lean.txt`. Checks the native signed action shift,
   modular phase factor, exclusion of integer ratios between two and
   three, Pell invariant, exact small bare revivals and the two large
   arithmetic cutoffs. The finite-only cutoff lemmas require no axioms;
   other standard Lean dependencies are printed. No analytical claim
   about functional calculus or quantum statistical limits is represented
   as entirely Lean-formalized.

The small-dimension spectral grid comparison has an actual gap margin:
its independent calculation at the bare matrix is transferred at the
literal pin by a deterministic projector-free perturbation/smooth-test
bound, not by using ordinary precision to perceive a $10^{-80}$ change.
