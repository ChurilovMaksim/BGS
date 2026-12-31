import Lean
/-! Exact scalar and counting kernels; no assertion about the asymptotic
native heat or positive pin is embedded as a Lean hypothesis. -/
namespace Bgs.PhysicalConcaveOrderTranslationFinite

theorem cayley_update (a b : Rat) :
 (1-a)*(1-b)=1-(a+b)+a*b := by grind

theorem cayley_positive (a b : Rat) :
 (1+a)*(1+b)=1+(a+b)+a*b := by grind

theorem schur_budget_residual (a v B : Rat) (h : v*(1-a*B)=B-a) :
 (a+v)=B*(1+a*v) := by grind

theorem closed_disk_kernel (r t : Rat) :
 (1-r)^2+4*r*t=1-2*r+r^2+4*r*t := by grind

theorem geom_tail (r g w : Rat) (h : (1-r)*w=1-g) :
 (1-r)*w*(1+g)=1-g^2 := by grind

theorem radial_weight_mass (a b : Rat) :
 (b+a)^2-(b-a)^2=4*a*b := by grind

theorem phi_increasing_normalized (u s h : Rat) (hh : 0 ≤ u) (hs : s ≤ h) :
 u*s ≤ u*h := Rat.mul_le_mul_of_nonneg_left hs hh

theorem trimmed_cap_combination (left right g k t : Rat)
 (hl : left ≤ g) (hr : right ≤ k*t) :
 left+right-k*t ≤ g := by grind

theorem cap_quantile_equality (left outside q t : Rat) (h : outside=(1-q)*t) :
 left+outside-(1-q)*t=left := by grind

theorem square_grid_ratio (g ell : Nat) : (g*ell)*ell = g*(ell*ell) := by grind

theorem fast_phase_character (x y b : Int) 
 (h : b ≤ x + b*y ∨ x+b*y ≤ -b) (hb : 0 < b) : x+b*y ≠ 0 := by omega

theorem half_period_shift (s j n : Rat) (h : 2*s*j=n) : s*j=n/2 := by grind

theorem dominant_and_secondary (A B C : Rat) :
 (A+B)-(A+C)=B-C := by grind

theorem peak_preserved_on_equal_legs (a b h : Rat) (ht : a=b) :
 (a+h)-(b+h)=0 := by grind

end Bgs.PhysicalConcaveOrderTranslationFinite
