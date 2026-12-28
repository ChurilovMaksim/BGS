import Std
import Std.Tactic

/- Narrow arithmetic kernels for the growing-degree homogenized gap.
   They do not formalize highest-weight classification, the Casimir identity,
   Bell vector overlap, operator norms, or native orbit averaging. -/

namespace BGS.GrowingDegreeGap

theorem prefix_sum_ge_count (xs : List Int) (h : ∀ x ∈ xs, 1 ≤ x) :
    (xs.length : Int) ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
      have ha : 1 ≤ a := h a (by simp)
      have ht : ∀ x ∈ xs, 1 ≤ x := by
        intro x hx
        exact h x (by simp [hx])
      have hs := ih ht
      simp only [List.length_cons, List.sum_cons]
      omega

/-- After establishing positive integral ordered prefixes, their sum gives
    the linear part of the normalized quadratic Casimir floor. -/
theorem balanced_casimir_numerator_floor (n squares prefixes numerator : Int)
    (hsquares : 2 ≤ squares) (hprefixes : n - 1 ≤ prefixes)
    (hformula : numerator = squares + 2 * prefixes) :
    2 * n ≤ numerator := by omega

/-- A scaled arithmetic form of the final four-leg gap deduction.
    The analytic pairing/Casimir estimates are hypotheses, not proved here. -/
theorem gap_budget (r unit rho err potential diag : Int)
    (hp : potential ≤ r * unit - (unit - rho) + err)
    (hd : diag = 2 * (r * unit) - 2 * potential) :
    2 * (unit - rho) - 2 * err ≤ diag := by omega

end BGS.GrowingDegreeGap


-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms BGS.GrowingDegreeGap.prefix_sum_ge_count
#print axioms BGS.GrowingDegreeGap.balanced_casimir_numerator_floor
#print axioms BGS.GrowingDegreeGap.gap_budget
