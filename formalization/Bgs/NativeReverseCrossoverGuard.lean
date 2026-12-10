import Mathlib.Data.Rat.Defs
import Mathlib.Tactic

namespace Bgs.NativeReverseCrossover

theorem matching_mixed_transpose (k l k' l' : ℤ)
    (hl : l = -1 ∨ l = 1) (hl' : l' = -1 ∨ l' = 1)
    (h : 4*k - 3*l = l') (h' : 4*k' - 3*l' = l) :
    l = l' ∧ k = l ∧ k' = l := by
  rcases hl with hL | hL <;> rcases hl' with hR | hR <;> omega

theorem literal_coefficient :
    (2 * ((1 : ℚ)^2 + 2*(1/2)^2 + 2*(-1/2)^2 + 4*(-1/4)^2)
      - 2*(1/2)^2) / 200^2 = 1/10000 := by norm_num

theorem quadratic_polarization (a b c x y u v : ℤ) :
    (a*(x+u)^2 + 2*b*(x+u)*(y+v) + c*(y+v)^2)
      - (a*x^2 + 2*b*x*y + c*y^2) - (a*u^2 + 2*b*u*v + c*v^2)
      = 2*(x*(a*u+b*v) + y*(b*u+c*v)) := by ring

theorem affine_pin_dimension (R B j e d : ℤ) (h : d = R+B-j-e) :
    d - R + e = B-j := by omega

#print axioms matching_mixed_transpose
#print axioms literal_coefficient
#print axioms quadratic_polarization
#print axioms affine_pin_dimension
end Bgs.NativeReverseCrossover
