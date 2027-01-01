import Std
import Std.Tactic

/-! Finite algebra/arithmetic in the universal raw contraction transfer.
Operator positivity, stationary dilation and inverse/rank identities are
proved in the accompanying written theorem. -/
namespace Bgs.EveryContractionRawTransfer

theorem contraction_defect (c : Rat) :
  2*(1-c)-(1-c)*(1-c)=1-c*c := by grind

theorem positive_transfer_interval (f h g : Rat)
    (hf : 0≤f ∧ f≤1) (hh : 0≤h ∧ h≤1) (hg : 0≤g ∧ g≤1) :
    0≤f*(1-h)+h*g ∧ f*(1-h)+h*g≤1 := by
  have hu : 0≤1-h := by grind
  have h1 := Rat.mul_nonneg hf.1 hu
  have h2 := Rat.mul_nonneg hh.1 hg.1
  have h3 := Rat.mul_le_mul_of_nonneg_right hf.2 hu
  have h4 := Rat.mul_le_mul_of_nonneg_left hg.2 hh.1
  grind

theorem radial_fixed_transfer (e f1 fm : Rat) :
  f1*(1-e/2)+(e/2)*fm = f1+(e/2)*(fm-f1) := by grind

theorem codim_budget (b r s : Nat) (hr:r≤2*b) (hs:s≤8*r) : s+b≤17*b := by omega

theorem adverse_difference_numerator (m : Rat) :
    2*(2*m+1)*(11*m+8)-(3*m+2)*(15*m+8)=-(m*m) := by grind

theorem adverse_limiting_difference : (11:Rat)/15-3/4 = -1/60 := by grind

#print axioms positive_transfer_interval
#print axioms codim_budget
#print axioms adverse_difference_numerator
end Bgs.EveryContractionRawTransfer
