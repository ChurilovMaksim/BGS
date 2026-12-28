import Std
/-! Exact finite bookkeeping for the localized trace bound. This does not
formalize semiclassical Egorov, the classical native gap, or the asymptotic count. -/
namespace Bgs.NativePolynomialQuantumOutlierCountFinite

/-- Cross terms of the two-vector Gram determinant in the trace Cauchy step. -/
theorem twoCellGram (a b c d : Int) :
    (a*a+b*b)*(c*c+d*d)-(a*c+b*d)^2 = (a*d-b*c)^2 := by grind

/-- Deterministic two-term squaring with no sign assumption. -/
theorem squaredLocalizationError (a b : Int) : (a+b)^2 ≤ 2*(a^2+b^2) := by
  have h := Int.sq_nonneg (a-b)
  have he : 2*(a^2+b^2)-(a+b)^2 = (a-b)^2 := by grind
  omega

/-- On integer-coded coefficients, any tensor degree at least two costs
no more than its square for normalized modulus in [0,1]. -/
theorem tensorPowerNumerator (a D n : Nat) (h : a ≤ D) :
    a^(2+n) ≤ a^2*D^n := by
  rw [Nat.pow_add]
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left h n)

/-- Splitting off the constant mode in a finite partition makes the cross
term vanish. List version, for arbitrary integer-coded centered errors. -/
theorem sumShift (xs : List Int) (m : Int) :
    (xs.map (fun x => x+m)).sum = xs.sum + xs.length*m := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    simp only [List.map_cons,List.sum_cons,List.length_cons,ih]
    simp only [Int.natCast_succ]
    grind

theorem centeredCrossVanishes (xs : List Int) (m : Int) (h : xs.sum=0) :
    (xs.map (fun x => x+m)).sum = xs.length*m := by
  rw [sumShift,h,Int.zero_add]

end Bgs.NativePolynomialQuantumOutlierCountFinite
#print axioms Bgs.NativePolynomialQuantumOutlierCountFinite.twoCellGram
#print axioms Bgs.NativePolynomialQuantumOutlierCountFinite.squaredLocalizationError
#print axioms Bgs.NativePolynomialQuantumOutlierCountFinite.tensorPowerNumerator
#print axioms Bgs.NativePolynomialQuantumOutlierCountFinite.sumShift
#print axioms Bgs.NativePolynomialQuantumOutlierCountFinite.centeredCrossVanishes
