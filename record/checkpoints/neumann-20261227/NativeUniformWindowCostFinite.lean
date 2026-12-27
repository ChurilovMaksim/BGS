import Std
/-! Narrow scalar/shift arithmetic for true pair-window cost comparison.
No formal native covariance, matrix norm or semiclassical limit. -/
namespace NativeUniformWindowCost

theorem shiftedDateRange (j k H : Nat) (hj : j<H-k) (hk : k<H) : j+k<H := by omega

theorem fixedShiftClock (j k : Int) : (j+k)-k=j := by omega

theorem scalarCauchyIdentity (a b : Int) :
  2*(a*a+b*b)-(a+b)*(a+b)=(a-b)*(a-b) := by
  simp only [Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub]
  omega

theorem scalarCauchy (a b : Int) : (a+b)*(a+b) ≤ 2*(a*a+b*b) := by
  have h := scalarCauchyIdentity a b
  have hn : 0 ≤ (a-b)*(a-b) := by
    by_cases h : 0 ≤ a-b
    · exact Int.mul_nonneg h h
    · have h' : a-b≤0 := by omega
      exact Int.mul_nonneg_of_nonpos_of_nonpos h' h'
  omega

theorem fixedShiftTriangleScalar (d x y e : Nat) (h : d≤x+y+e) : d-e≤x+y := by omega

theorem twoWindowCostSum (s1 s2 S err lower : Nat)
    (h1 : s1≤S) (h2 : s2≤S+err) (hl : lower≤s1+s2) : lower≤2*S+err := by omega

#print axioms shiftedDateRange
#print axioms fixedShiftClock
#print axioms scalarCauchyIdentity
#print axioms scalarCauchy
#print axioms fixedShiftTriangleScalar
#print axioms twoWindowCostSum
end NativeUniformWindowCost
