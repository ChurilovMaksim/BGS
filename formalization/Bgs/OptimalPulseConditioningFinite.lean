import Lean

/-! Elementary pointwise primal/dual threshold certificates, the rational
    tie case, and cancellation of the normalized signed transfer mass. -/
namespace Bgs.OptimalPulseConditioningFinite

def aa (x : Rat) : Rat := if x<0 then -x else x
def pos (x : Rat) : Rat := if x<0 then 0 else x

theorem signedWeakDual (z t L w : Rat) (hlo : -L≤w) (hhi : w≤L) :
 w*(z-t)≤L*aa (z-t) := by
 unfold aa
 split
 next hn =>
  have hp : 0≤-(z-t) := by grind
  have hh := Rat.mul_le_mul_of_nonneg_right hlo hp
  grind
 next hp =>
  have hz : 0≤z-t := by grind
  exact Rat.mul_le_mul_of_nonneg_right hhi hz

theorem positiveWeakDual (z t L w : Rat) (hlo : 0≤w) (hhi : w≤L) :
 w*(z-t)≤L*pos (z-t) := by
 unfold pos
 split
 next hn =>
  have hp : 0≤-(z-t) := by grind
  have hh := Rat.mul_nonneg hlo hp
  grind
 next hp =>
  have hz : 0≤z-t := by grind
  exact Rat.mul_le_mul_of_nonneg_right hhi hz

theorem signedAttainment (z t L : Rat) :
 (if z<t then -L else L)*(z-t)=L*aa (z-t) := by
 unfold aa
 split <;> split <;> grind

theorem positiveAttainment (z t L : Rat) :
 (if z<t then 0 else L)*(z-t)=L*pos (z-t) := by
 unfold pos
 split <;> split <;> grind

theorem tiedMassBalance :
 ((1:Rat)/8)*(-2)+(3/4)*(4/3)+(1/8)*2=1 ∧
 ((3:Rat)/4)*(4/3)+(1/8)*2*9=13/4 := by constructor <;> grind

theorem centeredSignedControl (M x c : Rat) :
 ((1-M*c)*(x-c)+(1+M*c)*(x+c))/2=x+M*c*c := by grind

end Bgs.OptimalPulseConditioningFinite
