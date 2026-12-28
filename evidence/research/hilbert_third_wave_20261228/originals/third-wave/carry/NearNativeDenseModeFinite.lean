import Std

/-! Exact finite arithmetic interface for the scalar information obstruction.
The native analytic pressure and operator trace estimates are not formalized
by these identities. -/

namespace Bgs.NearNativeDenseModeFinite

def weightedSum : List (Int × Int) → Int
 | [] => 0
 | x :: xs => x.1*x.2 + weightedSum xs

def weights : List (Int × Int) → Int
 | [] => 0
 | x :: xs => x.2 + weights xs

def shifted (z : Int) : List (Int × Int) → Int
 | [] => 0
 | x :: xs => (x.1+z)*x.2 + shifted z xs

/-- Adding a constant to all roots changes a tested character by exactly
the constant times the character sum. The integer components can be
cleared rational denominators; complex linearity follows componentwise. -/
theorem constant_mode_identity (xs : List (Int × Int)) (z : Int) :
    shifted z xs = weightedSum xs + z*weights xs := by
  induction xs with
  | nil => simp [shifted, weightedSum, weights]
  | cons p tail ih =>
    simp only [shifted, weightedSum, weights, ih, Int.add_mul, Int.mul_add]
    omega

theorem nonzero_character_unchanged
    (xs : List (Int × Int)) (z : Int) (h : weights xs=0) :
    shifted z xs = weightedSum xs := by
  rw [constant_mode_identity, h, Int.mul_zero, Int.add_zero]

/-- Primitive-only edit minus constant mode, cleared denominator:
the correction has exactly zero mean. -/
theorem primitive_correction_mean (p i z : Int) :
    p*(z*i)+i*(-z*p)=0 := by
  grind

/-- Real and imaginary components of i b f after multiplying by the
common positive denominator, with b=a+ib' and s=c+id.
This identity also covers collinear angular-moment degeneracy. -/
theorem phase_tangent_real (a b c d : Int) :
    -2*b*(a*d-b*c) =
      c*(a*a+b*b) -(c*(a*a-b*b)+2*d*a*b) := by
  grind

theorem phase_tangent_imag (a b c d : Int) :
    2*a*(a*d-b*c) =
      d*(a*a+b*b) -(2*c*a*b-d*(a*a-b*b)) := by
  grind

/-- A rational rotation with the same first-order phase as e^{it}
preserves the input modulus exactly; denominators cleared. -/
theorem rational_rotation_norm (u v : Int) :
    (4*v*v-u*u)*(4*v*v-u*u)+(4*u*v)*(4*u*v) =
      (4*v*v+u*u)*(4*v*v+u*u) := by
  grind

/-- The two sign choices always have the same quadratic gain, with
opposite linear cross terms; at least one therefore gains the square. -/
theorem quadratic_two_sign_gain (a b t : Int) :
    (a+t)*(a+t)+b*b+(a-t)*(a-t)+b*b =
      2*(a*a+b*b)+2*t*t := by
  grind

end Bgs.NearNativeDenseModeFinite

#print axioms Bgs.NearNativeDenseModeFinite.constant_mode_identity
#print axioms Bgs.NearNativeDenseModeFinite.nonzero_character_unchanged
#print axioms Bgs.NearNativeDenseModeFinite.primitive_correction_mean
#print axioms Bgs.NearNativeDenseModeFinite.phase_tangent_real
#print axioms Bgs.NearNativeDenseModeFinite.phase_tangent_imag
#print axioms Bgs.NearNativeDenseModeFinite.rational_rotation_norm
#print axioms Bgs.NearNativeDenseModeFinite.quadratic_two_sign_gain
