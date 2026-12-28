import Lean

/-! Scoped finite union, positive marker buffer, and witness normalization.
No formalized analytic trace estimate or native asymptotic is claimed. -/
namespace Bgs.NativeBufferedEncounterFinite

theorem unionTwo (x y : Rat) : 1-(1-x)*(1-y)=x+y-x*y := by grind

theorem unionThree (x y z : Rat) :
  1-(1-x)*(1-y)*(1-z)=x+y+z-x*y-x*z-y*z+x*y*z := by grind

theorem unionSymmetry (a b c d : Rat) :
  1-(1-a*b)*(1-c*d)*(1-b*a)*(1-d*c)=
  1-(1-b*a)*(1-d*c)*(1-a*b)*(1-c*d) := by grind

theorem unionProbability (x y : Rat) (hx : 0≤x ∧ x≤1) (hy : 0≤y ∧ y≤1) :
    0≤1-(1-x)*(1-y) ∧ 1-(1-x)*(1-y)≤1 := by
  have h := Rat.mul_nonneg (show 0≤1-x by grind) (show 0≤1-y by grind)
  have h' := Rat.mul_le_mul_of_nonneg_right (show 1-x≤1 by grind) (show 0≤1-y by grind)
  grind

theorem unionUpper (x y : Rat) (hx : 0≤x) (hy : 0≤y) :
    1-(1-x)*(1-y)≤x+y := by
  have h := Rat.mul_nonneg hx hy
  grind

theorem bufferSeparation (r u v : Rat) (hr : 0<r) (hu : u≤17*r/4) (hv : 23*r/4≤v) : r<v-u := by grind

theorem witnessTariff (n m : Rat) (hn : 0<n) : n*(m*m/n)=m*m := by
  rw [Rat.mul_comm]
  exact Rat.div_mul_cancel (by grind)

end Bgs.NativeBufferedEncounterFinite
