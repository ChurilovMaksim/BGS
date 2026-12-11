import Lean.Elab.Tactic.Omega

namespace Bgs.NativeMaximalDisjoint

/-- At modulus at least three, two distinct charges in {-1,0,1}
do not alias. This is the one-coordinate orthogonality prerequisite. -/
theorem no_alias (a b q k : Int) (ha : -1≤a ∧ a≤1)
    (hb : -1≤b ∧ b≤1) (hq : 3≤q) (h : a-b=k*q) : a=b := by
  have hk : k=0 := by
    by_cases h0 : k=0
    · exact h0
    · rcases Int.lt_or_gt_of_ne h0 with hp | hp
      · have hk' : k*q≤(-1)*q := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
        omega
      · have hk' : 1*q≤k*q := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
        omega
  simp [hk] at h
  omega

/-- An empty finite domain (2m>N) has no maximal-support charge. -/
theorem capacity (p n m N : Nat) (hp : p=m) (hn : n=m)
    (hd : p+n≤N) : 2*m≤N := by omega

/-- Scaled quaternion comparator: six equal complementary pairs
give raw ±3/2 in quarters, power 3/8 in sixteenths. -/
theorem quaternion_scaled : (6: Int)*1=6 ∧ 6*(-1: Int)=-6 ∧
    8*(6: Int)=3*16 := by decide

end Bgs.NativeMaximalDisjoint

#print axioms Bgs.NativeMaximalDisjoint.no_alias
#print axioms Bgs.NativeMaximalDisjoint.capacity
#print axioms Bgs.NativeMaximalDisjoint.quaternion_scaled
