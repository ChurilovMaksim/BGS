import Std
import Std.Tactic

/-! Finite algebra of the actual positive-aperture erasure theorem.
The true native entry estimate, Fejer majorant's elementary trigonometric
inequalities, operator duality and weak-law limit are in the written proof. -/
namespace Bgs.RawExteriorPositiveAperture

theorem soft_mask_weight (t s : Rat) (hs : 0≤s) (hs1:s≤1)
    (h:s*s=1-t) : 0≤1-s ∧ 1-s≤t := by
  have hh : s*s≤s*1 := Rat.mul_le_mul_of_nonneg_left hs1 hs
  grind

theorem positive_weight_square (p : Rat) (hp : 0≤p) (hp1:p≤1) : p*p≤p := by
  have h := Rat.mul_le_mul_of_nonneg_left hp1 hp
  grind

theorem cs_uniform_product (x y b : Rat) (_hx:0≤x) (hy:0≤y)
    (hb:0≤b) (hxb:x≤b) (hyb:y≤b) : x*y≤b*b := by
  have h₁ := Rat.mul_le_mul_of_nonneg_right hxb hy
  have h₂ := Rat.mul_le_mul_of_nonneg_left hyb hb
  exact Rat.le_trans h₁ h₂

theorem aperture_three_terms (x y z b : Rat) (hx:x≤b) (hy:y≤b) (hz:z≤b) :
    x+y+z≤3*b := by grind

theorem soft_expansion (p b : Rat) :
    b-(1-p)*b*(1-p)=p*b+b*p-p*b*p := by grind

theorem stationary_reconstruction (f1 h f : Rat) :
    f1*(1-h)+h*f=f1+h*(f-f1) := by grind

theorem primitive_rank_budget (b h t ti f br : Nat)
    (hh:h≤4*b) (ht:t≤2*b) (hti:ti≤2*b) (hf:f≤t+ti) (hbr:br≤h+f) :
    br≤8*b := by omega

theorem reciprocal_test_budget (k d : Nat) : (1+k)*d=d+k*d := by simp [Nat.add_mul]

#print axioms soft_mask_weight
#print axioms cs_uniform_product
#print axioms stationary_reconstruction
#print axioms primitive_rank_budget
end Bgs.RawExteriorPositiveAperture
