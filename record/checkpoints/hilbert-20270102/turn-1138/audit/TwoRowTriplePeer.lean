import Std
/-! Independent finite algebra for the two-opening inverse theorem. No formalization
of the analytic null-image or measurable reconstruction arguments is asserted. -/
namespace Bgs.TwoRowPeer
theorem mobius_minor (t u a b : Int) :
 (t-a)*(u-b)-(t-b)*(u-a) = (t-u)*(a-b) := by grind
theorem marks_minor_lhs (a b c d x y : Int) :
    d*(a*x+b*y)-b*(c*x+d*y) = (a*d-b*c)*x := by grind
theorem marks_minor_rhs (a b c d x y : Int) :
    a*(c*x+d*y)-c*(a*x+b*y) = (a*d-b*c)*y := by grind
theorem identical_trace_no_phase (p q : Int) : p*0=q*0 := by grind
theorem multiplication_phase_cancel (p q s : Int) (hs : s ≠ 0) (h : p*s=q*s) :
    p=q := by
      rw [← Int.mul_ediv_cancel p hs, h, Int.mul_ediv_cancel q hs]
theorem complex_correlation_real (a b c d : Int) :
    (a*c-b*d)^2+(a*d+b*c)^2=(a^2+b^2)*(c^2+d^2) := by grind
theorem difference_fourth_budget (s fourth : Int) (h : fourth ≤ 9*s) :
    2*fourth+6*s ≤ 24*s := by omega
theorem fourth_two_independent_even (x y : Int) :
    (x-y)^4+(x+y)^4=2*(x^4+6*x^2*y^2+y^4) := by grind
#print axioms mobius_minor
#print axioms marks_minor_lhs
#print axioms marks_minor_rhs
#print axioms identical_trace_no_phase
#print axioms multiplication_phase_cancel
#print axioms complex_correlation_real
#print axioms difference_fourth_budget
#print axioms fourth_two_independent_even
end Bgs.TwoRowPeer
