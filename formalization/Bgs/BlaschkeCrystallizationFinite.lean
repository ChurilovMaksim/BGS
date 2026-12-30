import Lean

/-! Finite signed-list, scalar and defect kernels only. The analytic counting,
winding, strict map characterization, coupling and zero localization are not formalized. -/
namespace Bgs.BlaschkeCrystallization

def posSum : List Int → Int
  | [] => 0
  | x::xs => max 0 x + posSum xs

theorem posSum_nonneg (xs : List Int) : 0 ≤ posSum xs := by
  induction xs with
  | nil => simp [posSum]
  | cons a xs ih => simp [posSum]; omega

theorem sum_le_posSum (xs : List Int) : xs.sum ≤ posSum xs := by
  induction xs with
  | nil => simp [posSum]
  | cons a xs ih => simp [posSum]; omega

theorem sum_posPart_le_sumPos (xs : List Int) : max 0 xs.sum ≤ posSum xs := by
  have a := posSum_nonneg xs
  have b := sum_le_posSum xs
  omega

theorem pos_member_forces_pos (xs : List Int) (v : Int) (h : v ∈ xs) (hv : 0 < v) :
    0 < posSum xs := by
  induction xs with
  | nil => simp at h
  | cons a xs ih =>
    simp only [List.mem_cons] at h
    simp only [posSum]
    rcases h with ha|ht
    · have h0 := posSum_nonneg xs
      omega
    · have h0 := ih ht
      omega

theorem neg_member_forces_defect (xs : List Int) (v : Int) (h : v ∈ xs) (hv : v < 0) :
    xs.sum < posSum xs := by
  induction xs with
  | nil => simp at h
  | cons a xs ih =>
    simp only [List.mem_cons] at h
    simp only [posSum,List.sum_cons]
    rcases h with ha|ht
    · have h0 := sum_le_posSum xs
      omega
    · have h0 := ih ht
      omega

theorem mixed_fiber_strict (xs : List Int) {v w : Int}
    (hv : v ∈ xs) (hw : w ∈ xs) (hp : 0 < v) (hn : w < 0) :
    max 0 xs.sum < posSum xs := by
  have a := pos_member_forces_pos xs v hv hp
  have b := neg_member_forces_defect xs w hw hn
  omega

theorem floor_affine_cleared (x y : Int) :
    y*(1-x*y)+(1-y)^2*x=x+y-2*x*y := by grind

theorem detector_complement_cleared (x y : Int) :
    (1-x*y)-(x+y-2*x*y)=(1-x)*(1-y) := by grind

theorem radial_factor_defect (r q u : Int) :
    (1+r^2*q^2-2*r*q*u)-(r^2+q^2-2*r*q*u)=(1-r^2)*(1-q^2) := by grind

theorem tangent_centers_mean (a x t p : Int) (h : t=p) :
    x-a*p+a*(t-p)=x-a*p := by subst t; simp

theorem couple_parseval_cleared (x y c : Int) :
    (x-c*y)^2=x^2+c^2*y^2-2*c*x*y := by grind

#print axioms posSum_nonneg
#print axioms sum_le_posSum
#print axioms sum_posPart_le_sumPos
#print axioms pos_member_forces_pos
#print axioms neg_member_forces_defect
#print axioms mixed_fiber_strict
#print axioms floor_affine_cleared
#print axioms detector_complement_cleared
#print axioms radial_factor_defect
#print axioms tangent_centers_mean
#print axioms couple_parseval_cleared
end Bgs.BlaschkeCrystallization
