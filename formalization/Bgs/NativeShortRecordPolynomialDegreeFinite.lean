import Lean

/-! Finite signed mode, polynomial separation, and exact circular constants
in TRACE-2039. No analytic BGS limit, native pulse law, or full matrix
resolvent estimate is formalized by these finite kernels. -/
namespace Bgs.NativeShortRecordPolynomialDegreeFinite

/-- A collision block in the expansion of a monomial of recorded clocks
has signed total frequency at most its number of factors times the cutoff. -/
theorem signed_clock_sum (M : Int) (xs : List Int)
    (bounds : ∀ a ∈ xs, -M ≤ a ∧ a ≤ M) :
    -(xs.length : Int)*M ≤ xs.sum ∧ xs.sum ≤ (xs.length : Int)*M := by
  induction xs with
  | nil => simp
  | cons a rest ih =>
    have ha := bounds a (by simp)
    have hb : ∀ b ∈ rest, -M ≤ b ∧ b ≤ M := by
      intro b hs
      exact bounds b (by simp [hs])
    have hi := ih hb
    simp only [List.sum_cons,List.length_cons,Int.natCast_succ]
    grind

/-- One identical output expectation cannot uniformly approximate two
quantities separated by twice the strict accuracy margin. -/
theorem matched_expectation_obstruction (v w x e : Rat) (sep : 2*e ≤ w-v)
    (first : x-v < e) : ¬ w-x < e := by grind

private theorem pow_one_lower (b : Rat) (hb : 1 ≤ b) (k : Nat) : 1 ≤ b^k := by
  have h0 : 0 ≤ b := by grind
  induction k with
  | zero => simp
  | succ i ih =>
    rw [Rat.pow_succ]
    have hh := Rat.mul_le_mul_of_nonneg_right ih h0
    grind

/-- The noncommutative telescoping proof uses this scalar budget for
inserting one more near-isotropic covariance, valid for growing cycle length. -/
theorem covariance_step (k : Nat) (e b d : Rat) (he : 0 ≤ e)
    (hb : 1 ≤ b) (hd : d ≤ (k:Rat)*e*b^k) :
    b*d+e ≤ ((k+1:Nat):Rat)*e*b^(k+1) := by
  have h0 : 0 ≤ b := by grind
  have hp := pow_one_lower b hb k
  have hx := Rat.mul_le_mul_of_nonneg_left hd h0
  have hy := Rat.mul_le_mul_of_nonneg_right hp he
  have hz := Rat.mul_le_mul_of_nonneg_left hb (show 0 ≤ e*b^k by
    have h1 : (0:Rat) ≤ b^k := by grind
    exact Rat.mul_nonneg he h1)
  simp only [Rat.pow_succ]
  grind

end Bgs.NativeShortRecordPolynomialDegreeFinite

#print axioms Bgs.NativeShortRecordPolynomialDegreeFinite.signed_clock_sum
#print axioms Bgs.NativeShortRecordPolynomialDegreeFinite.matched_expectation_obstruction
#print axioms Bgs.NativeShortRecordPolynomialDegreeFinite.covariance_step
