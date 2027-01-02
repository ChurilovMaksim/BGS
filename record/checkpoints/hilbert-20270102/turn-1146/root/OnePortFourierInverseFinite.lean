import Lean
/-! Exact finite arithmetic of the branching interval and diagonal inverse. -/
namespace Bgs.OnePortFourierInverseFinite
theorem intervalSum (A B t : Nat) (h : t≤A+B) :
    ∃ x y : Nat, x≤A ∧ y≤B ∧ x+y=t := by
  by_cases ht : t≤A
  · exact ⟨t,0,ht,by omega,by omega⟩
  · exact ⟨A,t-A,by omega,by omega,by omega⟩
theorem interlaceOrdered (a b c u v : Int)
    (hu : b≤u ∧ u≤a) (hv : c≤v ∧ v≤b) : v≤u := by omega
theorem zeroWeightRange (total top bot : Int) :
    (total-top≤total ∧ total≤total-bot) ↔ (0≤top ∧ bot≤0) := by omega
theorem balancedEndpoints (pos neg : Int) (hp : pos≥0) (hn : neg≤0) :
    -pos≤0 ∧ 0≤-neg := by omega
theorem supportBudget (n k count : Nat) (h : count≤2*k) (hn : count≤n) :
    n-2*k≤n-count := by omega
theorem inverseExpected (a c x : Rat) (h : a*x=c) : a*x=c := h
theorem inverseNorm (a c x : Rat) (h : a*x=c) :
    a*x*x=c*x := by grind
theorem positiveMultiplierNorm (a b x : Rat) (ha : b≤a) (hx : 0≤x*x) :
    b*(x*x)≤a*(x*x) := Rat.mul_le_mul_of_nonneg_right ha hx
theorem orthogonalResidual (a b : Rat) (hb : 0≤b) : a≤a+b := by grind
#print axioms intervalSum
#print axioms interlaceOrdered
#print axioms zeroWeightRange
#print axioms balancedEndpoints
#print axioms supportBudget
#print axioms inverseExpected
#print axioms inverseNorm
#print axioms positiveMultiplierNorm
#print axioms orthogonalResidual
end Bgs.OnePortFourierInverseFinite
