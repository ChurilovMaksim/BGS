import Mathlib

/-! Finite algebraic margins for terminal continuation and rooted schedules.
The hyperbolic, analytic, and symbolic transfer estimates are separate. -/
namespace Bgs

theorem terminal_macro_exponent_margin :
    (6/5 : ℚ) - (9/5)/2 = 3/10 := by norm_num

theorem terminal_pair_absolute_gain (n c b : ℝ)
    (hn : 0 < n) (h : b ≤ c/n) :
    n*b ≤ c := by
  have h' := (le_div_iff₀ hn).mp h
  nlinarith only [h']

/-- Rooted relative-cycle duration changes are local oriented differences;
    their algebraic equivalence follows from equal neighboring shifts. -/
theorem rooted_duration_shift_eq (d u v w : ℤ) (h : u = v) :
    d+u-w = d+v-w := by rw [h]

/-- Exact sign-cone factorization for the anisotropic weight exponent.
    The input unstable and output stable signs are fixed in the two cones. -/
theorem bloch_sign_cone_ratio (s s' u u' signs signu : ℝ)
    (hs : signs*s' = |s'|) (hu : signu*u = |u|) :
    (|s'|-|u'|)-(|s|-|u|) =
        signs*(s'-s)-signu*(u'-u)
        +(signs*s-|s|)+(signu*u'-|u'|) := by
  rw [← hs, ← hu]
  ring

#print axioms bloch_sign_cone_ratio

#print axioms terminal_macro_exponent_margin
#print axioms terminal_pair_absolute_gain
#print axioms rooted_duration_shift_eq

end Bgs
