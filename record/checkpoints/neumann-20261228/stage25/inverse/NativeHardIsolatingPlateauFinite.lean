import Lean

/-! Scoped finite algebra of the odd binomial amplifier, hard root isolation
and trace-sector splitting. The actual porous Fourier uncertainty, packet
propagation and exact W6 marked transfer are analytic arguments, not Lean
claims in this file. -/
namespace Bgs.NativeHardIsolatingPlateauFinite

def majority3 (t : Rat) : Rat := 3*t^2*(1-t)+t^3

def majority5 (t : Rat) : Rat := 10*t^3*(1-t)^2+5*t^4*(1-t)+t^5

theorem oddMajority3Reflection (t : Rat) : majority3 (1-t)=1-majority3 t := by
  simp [majority3]; grind

theorem oddMajority5Reflection (t : Rat) : majority5 (1-t)=1-majority5 t := by
  simp [majority5]; grind

theorem insidePlateauStep (x y e f : Rat)
    (hx : 0≤x ∧ x≤1) (hy : 0≤y ∧ y≤1)
    (he : 1-x≤e) (hf : 1-y≤f) : 1-x*y≤e+f := by
  have h := Rat.mul_le_mul_of_nonneg_right hx.2 (show 0≤1-y by grind)
  grind

theorem oneOutsideDate (x y e : Rat)
    (hx : 0≤x ∧ x≤e) (hy : 0≤y ∧ y≤1) : 0≤x*y ∧ x*y≤e := by
  have h := Rat.mul_nonneg hx.1 hy.1
  have h' := Rat.mul_le_mul_of_nonneg_left hy.2 hx.1
  grind

theorem weightedConvolutionAbsorption (x c r : Rat)
    (hx : 0≤x) (hr : 0≤r ∧ r≤1/2) (h : x≤c+r*x) : x≤2*c := by
  have h' := Rat.mul_le_mul_of_nonneg_right hr.2 hx
  grind

theorem positiveDampingLoss (t : Rat) (ht : 0≤t ∧ t≤1) :
    1-t≤1-t*t ∧ (1-t)^2≤1-t*t := by
  have h := Rat.mul_le_mul_of_nonneg_left ht.2 ht.1
  grind

theorem fullHardShoreSignedDifference (x y u v : Rat) :
    x*x+y*y-((x-u)^2+(y-v)^2)=2*(x*u+y*v)-(u*u+v*v) := by grind

theorem logarithmicExponentTariff (k : Int) : -(2*k)+(2*k+2)=2 := by omega

end Bgs.NativeHardIsolatingPlateauFinite
