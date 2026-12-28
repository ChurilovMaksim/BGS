import Lean

/-! Exact finite arithmetic kernels for the source-cubic transport
estimate and sharpness exponents; no formalization of the full analytic transfer. -/
namespace Bgs.NativeRmsCanonicalTransferFinite

theorem badMassStep (k total x R : Rat) (h : k*R*R≤total)
    (hx : R*R≤x*x) : (k+1)*R*R≤total+x*x := by grind

theorem cubeSplitIdentity (a b : Rat) :
    (a+b)^3-a^3-b^3=3*a*b*(a+b) := by grind

theorem cubeSplit (a b : Rat) (ha : 0≤a) (hb : 0≤b) :
    a*a*a+b*b*b≤(a+b)*(a+b)*(a+b) := by
  have hab : 0≤a+b := by grind
  have hp := Rat.mul_nonneg ha hb
  have hpp := Rat.mul_nonneg hp hab
  grind

/-- When total bad squared energy E≥b and E³<S, b²≤sqrt(SE)
in its cleared, squared form. -/
theorem smallRadiusCleared (b E S : Rat) (hb : 0≤b) (hE : b≤E)
    (hS : E*E*E≤S) :
    b*b*b*b≤S*E := by
  have hEn : 0≤E := by grind
  have hEq : b*b≤E*E := by
    have h1 := Rat.mul_le_mul_of_nonneg_right hE hb
    have h2 := Rat.mul_le_mul_of_nonneg_left hE hEn
    grind
  have hEqn : 0≤b*b := Rat.mul_nonneg hb hb
  have hEn2 : 0≤E*E := Rat.mul_nonneg hEn hEn
  have h1 := Rat.mul_le_mul_of_nonneg_right hEq hEqn
  have h2 := Rat.mul_le_mul_of_nonneg_left hEq hEn2
  have h3 := Rat.mul_le_mul_of_nonneg_right hS hEn
  grind

/-- Exact source power budget exponent, after clearing denominator 2. -/
theorem sharpExponent (p a : Rat) (h : p-2≤2*(p-1)*a) :
    p-2*(p-1)*a≤2 := by grind

theorem badGoodBudget (bg bb gg g b : Rat)
    (hbg : bg≤g*b) (hbb : bb≤b*b) (hgg : gg≤g) :
    gg+bg+bb≤g+g*b+b*b := by grind

end Bgs.NativeRmsCanonicalTransferFinite
#print axioms Bgs.NativeRmsCanonicalTransferFinite.badMassStep
#print axioms Bgs.NativeRmsCanonicalTransferFinite.cubeSplitIdentity
#print axioms Bgs.NativeRmsCanonicalTransferFinite.cubeSplit
#print axioms Bgs.NativeRmsCanonicalTransferFinite.smallRadiusCleared
#print axioms Bgs.NativeRmsCanonicalTransferFinite.sharpExponent
#print axioms Bgs.NativeRmsCanonicalTransferFinite.badGoodBudget
