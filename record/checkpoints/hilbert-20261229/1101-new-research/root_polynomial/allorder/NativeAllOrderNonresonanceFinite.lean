import Std
/-! Finite adjacent-gap telescoping and correction coefficient kernels only.
No spectral analytic or transcendence theorem is represented in Lean here. -/
namespace Bgs.NativeAllOrderNonresonanceFinite

theorem adjacent_factor_exponent (a b c k l m : Int) :
  k*a+l*b+m*c=m*(a+b+c)+(k-l)*a+(l-m)*(a+b) := by
  simp [Int.mul_add, Int.sub_mul]
  omega

theorem nonuniform_active (k l m : Int) (h : ¬ (k=l ∧ l=m)) : k-l≠0 ∨ l-m≠0 := by omega

theorem lowest_gap_unique (a b c : Nat) (hab : a<b) (hac : a<c) : a ≠ b ∧ a ≠ c := by omega

theorem signed_correction_nonzero (k l C : Int) (hk : k≠l) (hC : C≠0) : (k-l)*C ≠ 0 := by
  exact Int.mul_ne_zero (by omega) hC

theorem equal_leading_counterexample : (2:Int)+(-5)+3=0 ∧ 2*5+(-5)*2+3*0=0 ∧ (2:Int)≠(-5) := by decide
end Bgs.NativeAllOrderNonresonanceFinite
#print axioms Bgs.NativeAllOrderNonresonanceFinite.adjacent_factor_exponent
#print axioms Bgs.NativeAllOrderNonresonanceFinite.nonuniform_active
#print axioms Bgs.NativeAllOrderNonresonanceFinite.lowest_gap_unique
#print axioms Bgs.NativeAllOrderNonresonanceFinite.signed_correction_nonzero
#print axioms Bgs.NativeAllOrderNonresonanceFinite.equal_leading_counterexample
