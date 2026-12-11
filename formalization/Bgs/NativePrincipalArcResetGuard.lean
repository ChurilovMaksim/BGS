import Lean.Elab.Tactic.Omega

/-! Finite integer controls for the native principal Dirichlet reset.
The Green kernel, phase selection, and operator estimates are analytic. -/

namespace Bgs.NativePrincipalArcReset

theorem integer_below_one_is_zero (d n : Int)
    (hn : 0 < n) (ha : -n < d * n) (hb : d * n < n) : d = 0 := by
  by_cases hp : 0 < d
  · have hh := Int.mul_le_mul_of_nonneg_right (show 1 ≤ d from by omega) (show 0 ≤ n from by omega)
    simp only [Int.one_mul] at hh
    omega
  · by_cases hm : d < 0
    · have hh := Int.mul_le_mul_of_nonneg_right (show d ≤ -1 from by omega) (show 0 ≤ n from by omega)
      simp only [Int.neg_mul, Int.one_mul] at hh
      omega
    · omega

theorem reset_force_conditions (a b c d : Int) (hb : b = 0) (hc : c = 0) :
    (6*b-a-c=0 ∧ 6*c-b-d=0) ↔ (a=0 ∧ d=0) := by omega

theorem fit_pigeonhole (k bad free : Nat)
    (hbad : 3*bad ≤ 37*k) (hfree : 51*k+5 ≤ free) :
    4*bad+3 < free := by omega

theorem no_alias_under_total_cutoff (N k : Nat) (r : Int)
    (hN : 72*k < N)
    (hl : -(36*(k:Int)) ≤ r) (hr : r ≤ 36*(k:Int)) :
    -(N:Int) < 2*r ∧ 2*r < (N:Int) := by omega

theorem reset_edge_has_order_zero (k x : Nat) (hk : 36*k ≤ x) (hx : x < 6) :
    k = 0 := by omega

end Bgs.NativePrincipalArcReset

#print axioms Bgs.NativePrincipalArcReset.integer_below_one_is_zero
#print axioms Bgs.NativePrincipalArcReset.reset_force_conditions
#print axioms Bgs.NativePrincipalArcReset.fit_pigeonhole
#print axioms Bgs.NativePrincipalArcReset.no_alias_under_total_cutoff
#print axioms Bgs.NativePrincipalArcReset.reset_edge_has_order_zero
