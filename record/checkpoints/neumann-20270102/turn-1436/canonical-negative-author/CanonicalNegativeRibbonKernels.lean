import Std
namespace CanonicalNegativeRibbonKernels
open Lean.Grind
/-- Each column's differential area is evaluated in its own transversal. All columns have the same orientation. -/
def sqsum : List (Int × Int) → Int
 | [] => 0
 | (j,w)::xs => j*w+sqsum xs

def widths : List (Int × Int) → Int
 | [] => 0
 | (_,w)::xs => w+widths xs

theorem positive_ribbon_lower (xs:List (Int × Int)) (a:Int)
 (h:∀ p∈xs, a≤p.1 ∧ 0≤p.2) : a*widths xs≤sqsum xs := by
 induction xs with
 | nil => simp [sqsum,widths]
 | cons x xs ih =>
   have h1:=h x (by simp)
   have ht:=ih (by intro p hp; exact h p (by simp [hp]))
   have d:0≤(x.1-a)*x.2:=Int.mul_nonneg (by omega) h1.2
   rcases x with ⟨j,w⟩
   simp only [sqsum,widths]
   grind

theorem positive_ribbon_upper (xs:List (Int × Int)) (a:Int)
 (h:∀ p∈xs, p.1≤a ∧ 0≤p.2) : sqsum xs≤a*widths xs := by
 induction xs with
 | nil => simp [sqsum,widths]
 | cons x xs ih =>
   have h1:=h x (by simp)
   have ht:=ih (by intro p hp; exact h p (by simp [hp]))
   have d:0≤(a-x.1)*x.2:=Int.mul_nonneg (by omega) h1.2
   rcases x with ⟨j,w⟩
   simp only [sqsum,widths]
   grind

theorem two_true_signed_columns_cannot_cancel (j k u v:Int)
 (hj:1≤j) (hk:1≤k) (hu:1≤u) (hv:1≤v): 2≤j*u+k*v := by
 have a:=Int.mul_nonneg (show 0≤j-1 by omega) (show 0≤u by omega)
 have b:=Int.mul_nonneg (show 0≤k-1 by omega) (show 0≤v by omega)
 grind

/-- Smooth perturbations of each local product cost the sum of the sup-seminorm terms, not their product as an artificial leading term. -/
theorem directional_product_difference (f g h k:Int):
 (f*g-h*k)=(f-h)*g+h*(g-k) := by grind

theorem mixed_inner_calendar_forces_larger_partner (r s d j:Int)
 (hr:r<0) (hd:0<d) (hj:0≤j) (H:r+s≥d+j) : s≥d+(-r) ∧ s>0 := by omega

theorem no_double_negative (r s d j:Int) (hr:r<0) (hs:s<0)
 (hd:0<d) (hj:0≤j): r+s < d+j := by omega

theorem far_diagonal_bound_geometry (s d:Int) (h:d≤s) (p:0≤d):
 2*s-d≥s ∧ d+s+max d (s-d)≤3*s := by omega

theorem fixed_numerical_cut_contains_all_negative_and_slip (r s d l:Int)
 (hr:r<0) (hd:0≤d) (a:s≥d-r) (b:s≤55*l) : -55*l≤r ∧ d≤55*l := by omega

theorem all_sign_penalty_upper : (55:Int)*20*1=1100 ∧ 165*1≤170 := by decide

theorem canonical_half_uses_one_power_not_two (n:Int): (n-1)+1=n ∧ (n-2)+2=n := by omega

theorem stable_transversal_inverse_ribbon (p r a b:Int):
 p*r*(a+b) = p*r*a+p*r*b := by grind

theorem exact_degree_in_the_negative_width (r s d j:Int) (h:r+s=d+j):
 (d-r)-s= -j := by omega

theorem native_positive_antidiagonal_envelope_at_edge (d j:Int)
 (hd:0≤d) (hj:0≤j) (du:d≤1480) (ju:j≤10):
 -(296000:Int)+100*d+98*(d+j) ≤ -1980 := by omega

theorem true_positive_far_tail_in_canonical_units: (1000:Int)*20-499*55< -7000 := by decide

theorem wrong_treatments_of_long_ribbon_and_normalization :
 (5:Int)+7>5-7 ∧ (-196+148+146)>0 ∧ -296+148+146<0 := by decide

#print axioms positive_ribbon_lower
#print axioms positive_ribbon_upper
#print axioms two_true_signed_columns_cannot_cancel
#print axioms directional_product_difference
#print axioms mixed_inner_calendar_forces_larger_partner
#print axioms no_double_negative
#print axioms far_diagonal_bound_geometry
#print axioms fixed_numerical_cut_contains_all_negative_and_slip
#print axioms all_sign_penalty_upper
#print axioms canonical_half_uses_one_power_not_two
#print axioms stable_transversal_inverse_ribbon
#print axioms exact_degree_in_the_negative_width
#print axioms native_positive_antidiagonal_envelope_at_edge
#print axioms true_positive_far_tail_in_canonical_units
#print axioms wrong_treatments_of_long_ribbon_and_normalization
end CanonicalNegativeRibbonKernels
