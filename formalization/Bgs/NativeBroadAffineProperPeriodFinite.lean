import Lean
namespace Bgs.NativeBroadAffineProperPeriodFinite
-- Bounded scalar kernels only. The physical toral fold and operator estimates are analytic.
theorem affineCenterCorrection (T z d d' b : Rat) (hb : b = T*d-d') :
  T*z+b+d'=T*(z+d) := by grind
theorem differenceRecurrence (T d d' r n n' b b' : Rat)
    (hr : r = T*d + (n'-b')-(n-b)) (hd : d'=T*d+n'-n) :
    d'-r=b'-b := by grind
theorem commonSeamShift (k₀ k₁ k₂ r₀ r₁ q₀ q₁ : Rat)
    (hq₀ : q₀=k₀-k₁) (hq₁ : q₁=k₂-k₁)
    (hr : k₂=k₀+r₀-r₁) (he : r₀=r₁) : q₀=q₁ := by grind
theorem tensorTelescopingCount (m k h : Nat) (hm : m=k*h) : h*k=m := by
  calc
    h*k=k*h := Nat.mul_comm h k
    _=m := hm.symm
theorem apertureSlack (s : Rat) (hs : 0 ≤ s) : 32*s+8 ≤ 40*s+8 := by grind
theorem halfPeriodOnly (m k h : Nat) (hk : 2 ≤ k) (hm : m=k*h)
    (hlarge : m < 3*h) : k=2 := by
  by_cases hh : k=2
  · exact hh
  · have h3 : 3 ≤ k := by omega
    have hb : 3*h ≤ k*h := Nat.mul_le_mul_right h h3
    omega
#print axioms affineCenterCorrection
#print axioms differenceRecurrence
#print axioms commonSeamShift
#print axioms tensorTelescopingCount
#print axioms apertureSlack
#print axioms halfPeriodOnly
end Bgs.NativeBroadAffineProperPeriodFinite
