import Std
import Std.Tactic

/-! Finite algebra of the effective visibility gap transfer. This does not
formalize Roy's transcendence measure or the actual gap estimates. -/
namespace Bgs.EffectiveIntensityVisibility

theorem residualLower (eps eta delta : Rat) (hd : delta>0)
    (h : eta/2≤2*eps/delta) : eta*delta/4≤eps := by
  have hd0 : 0≤delta := by grind
  have h1 := Rat.mul_le_mul_of_nonneg_right h hd0
  have he1 : eta/2*delta=eta*delta/2 := by grind
  have he2 : 2*eps/delta*delta=2*eps := by grind
  rw [he1,he2] at h1
  grind

theorem spectralRadiusTransfer (a eta delta : Rat) (_ha : 0≤a) (hb : a≤1)
    (_heta : 0≤eta) (_hdelta : 0≤delta)
    (h : eta^2*delta^2/16≤1-a^2) : a≤1-eta^2*delta^2/32 := by
  have hz : (1-a)*(1-a)≥0 := Rat.mul_nonneg (by grind) (by grind)
  grind

theorem doubleBudget (n : Int) : 2*(n*(n-1)/2)≤n*(n-1) := by omega

theorem subsetDimension (n b : Int) : n*n-(n-b)=n*n-n+b := by grind

theorem determinantProductBound (a b : Rat) (ha : 0≤a) (hb : b≤1) : a*b≤a := by
  have h := Rat.mul_le_mul_of_nonneg_left hb ha
  grind

theorem contactNormalization (full ext b n : Rat) (h : full=n) (h2 : ext=n-b) : full-ext=b := by grind

#print axioms residualLower
#print axioms spectralRadiusTransfer
#print axioms subsetDimension
end Bgs.EffectiveIntensityVisibility
