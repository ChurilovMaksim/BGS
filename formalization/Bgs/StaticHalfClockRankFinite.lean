import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

import Mathlib.Tactic.FieldSimp
-- The combined orthonormal near-mode count is bounded by the ordinary HS energy.
theorem rank_from_energy (r E e : ℝ) (he : e ≤ 1/2) (hr : 0 ≤ r)
    (h : (1-e)*r ≤ E) : r ≤ 2*E := by nlinarith

-- Positive radial cutoff translates to square defect.
theorem schur_phase_defect (x : ℝ) (_hx : 0 ≤ x) (hx' : x ≤ 1) : 1-x^2 ≤ 2*(1-x) := by nlinarith

-- One weighted average has N^-2 normalization and O(N) terms.
theorem canonical_rank_margin (N r : ℝ) (hN : 0 < N) : (N*r)/(N*N) = r/N := by field_simp

#print axioms rank_from_energy
#print axioms schur_phase_defect
#print axioms canonical_rank_margin
