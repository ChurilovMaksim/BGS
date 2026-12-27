import Mathlib

/-! Universal finite-field algebra behind CAYLEY-001--004.
    No external curve point theorem or finite-field cardinality theorem is asserted. -/
namespace Bgs.CayleyGeneralAlgebra

variable {F : Type*} [Field F]

def cay (x : F) := (x + 1) / (x - 1)

theorem cay_diff (u v : F) (hu : u ≠ 1) (hv : v ≠ 1) :
    cay u - cay v = 2*(v-u)/((u-1)*(v-1)) := by
  unfold cay
  field_simp [sub_ne_zero.mpr hu, sub_ne_zero.mpr hv] <;> ring

theorem cay_sum (u v : F) (hu : u ≠ 1) (hv : v ≠ 1) :
    cay u + cay v = 2*(u*v-1)/((u-1)*(v-1)) := by
  unfold cay
  field_simp [sub_ne_zero.mpr hu, sub_ne_zero.mpr hv] <;> ring

theorem reconstruct_pair (u v : F) (h : u ≠ v) :
    u*((1-v)/(u-v)) - (1-v)/(u-v) =
      (u-1)*(v-1)/(v-u) := by
  field_simp [sub_ne_zero.mpr h, sub_ne_zero.mpr (Ne.symm h)] <;> ring

theorem coupling_count_bookkeeping (p k : ℤ) :
    (k*(p-3)+1)^2 + (k*(p-3)+1) -
      2*(k^2*(p-4)+3*k-1) +
      2*(p-2)*(k-1)*(k-2) + (p-2)^2 =
      (k^2+1)*p^2-(6*k^2+3*k)*p+13*k^2-3*k := by ring

theorem collision_numerator (a b c d : F)
    (ha : a ≠ 1) (hb : b ≠ 1) (hc : c ≠ 1) (hd : d ≠ 1) :
    (cay c-cay d-cay a+cay b)*(a-1)*(b-1)*(c-1)*(d-1) =
    2*(c*d*a-c*d*b-c*a*b+2*c*b-c+d*a*b-2*d*a+d+a-b) := by
  unfold cay
  field_simp [sub_ne_zero.mpr ha, sub_ne_zero.mpr hb,
    sub_ne_zero.mpr hc, sub_ne_zero.mpr hd] <;> ring

theorem bilinear_determinant (t : F) :
    (2-t)*(-(2+t))-t*t = -4 := by ring

def curve (r s x y : F) :=
  (1-s)*y*(r*x-1)*(x-1)-(1-r)*x*(s*y-1)*(y-1)

theorem diagonal_factor (r x y : F) :
    curve r r x y = -(r-1)*(x-y)*(r*x*y-1) := by
  unfold curve
  ring

theorem restoration_bookkeeping (k d : ℤ) :
    (2*k*(k-1)-k+d)-4*(k-1) = 2*k^2-7*k+4+d := by ring

end Bgs.CayleyGeneralAlgebra
