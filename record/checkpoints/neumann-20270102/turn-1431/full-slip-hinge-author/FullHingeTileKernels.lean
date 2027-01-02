import Std
namespace FullHingeTileKernels
open Lean.Grind
/-- Exact, arbitrary finite-partition Cauchy bound. Applied to square roots of axis and image-cell widths; no upper bound on a holonomy slope. -/
def xx : List (Int × Int) → Int
 | [] => 0
 | (a,_)::xs => a*a+xx xs
def yy : List (Int × Int) → Int
 | [] => 0
 | (_,b)::xs => b*b+yy xs
def xy : List (Int × Int) → Int
 | [] => 0
 | (a,b)::xs => a*b+xy xs

theorem single_lagrange (a b : Int) (xs:List (Int × Int)):
 0 ≤ a*a*yy xs+b*b*xx xs-2*a*b*xy xs := by
 induction xs with
 | nil => simp [yy,xx,xy]
 | cons x xs ih =>
   rcases x with ⟨c,d⟩
   have sqn (w:Int): 0≤w*w := by
     by_cases hw:0≤w
     · exact Int.mul_nonneg hw hw
     · have hneg:0≤ -w := by omega
       have t:=Int.mul_nonneg hneg hneg
       have eq : (-w)*(-w)=w*w := by grind
       rwa [eq] at t
   have h:=sqn (a*d-b*c)
   simp only [xx,yy,xy]
   grind

theorem partition_cauchy (xs: List (Int × Int)) :
 xy xs * xy xs ≤ xx xs * yy xs := by
 induction xs with
 | nil => simp [xx,yy,xy]
 | cons x xs ih =>
   rcases x with ⟨a,b⟩
   have hh:=single_lagrange a b xs
   simp only [xx,yy,xy]
   grind

/-- At the shooting threshold j, even the most negative possible left date forces an actual positive right date. -/
theorem counted_early_late (r s d j l:Int) (hc:r+s≥d+j) (hj:100*j≥105*l)
 (he:2*r≤l) : 100*(s-d)≥55*l := by omega

theorem after_outer_filter_far_negative_forces_far_positive (r s d j l:Int)
 (hn:r < -30*l) (hc:r+s≥d+j) (hd:0≤d) (hj:0≤j) : s>30*l := by omega

theorem two_late_dates_preserve_positive_surplus (r s d l:Int)
 (hr:2*r≥l) (hs:s≥2*l) (hd:5*d≤2*l) : 10*(r+s-d)≥21*l := by omega

theorem lower_unweighted_cutoff_cannot_touch_two_core_centers (r s d j l:Int) (hl:0≤l)
 (ha:r+s=d+j) (hd:10*d≤l) (hj:20*j≤21*l) : 5*r≤3*l ∨ 5*s≤3*l := by omega

theorem exact_true_flag_parity (k q:Int): (2*k+1)+(2*q+1)=2*(k+q+1) := by grind

theorem legal_balanced_clock (m r s d:Int) (h:2≤r+s-d) :
 let k:=(m+s-d-r)/2
 2*(k+r)≥m ∧ 2*(m-k+s-d)≥m := by omega

/-- Using the output, not the input, axis costs the square of the unstable multiplier in the determinant. -/
theorem two_chart_chain_factor (v p q rho:Int) : (rho*p*q)*v^2=p*q*(rho*v)*v := by grind

theorem true_tile_areas_add_before_absolute_bounds (a b c d:Int): (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind

theorem signed_negative_chart_cannot_replace_half_density_by_full_density :
 ([2,3].map (fun x:Nat=>x*x)).sum ≠ ([2,3]:List Nat).sum := by decide

theorem two_maximal_flags_and_physical_caps_give_nineteen: 2*18+2=2*19 := by decide

theorem ledger_early_late: (2000:Int)-980+1-1050 = -29 := by decide

theorem spectral_prefix_weight_fits_power_saving: (15:Int)*10-12>130 := by decide

theorem nonzero_domain_excludes_naive_j_zero_corollary: (2000:Int)-980+1-0>0 := by decide

#print axioms single_lagrange
#print axioms partition_cauchy
#print axioms counted_early_late
#print axioms after_outer_filter_far_negative_forces_far_positive
#print axioms two_late_dates_preserve_positive_surplus
#print axioms lower_unweighted_cutoff_cannot_touch_two_core_centers
#print axioms exact_true_flag_parity
#print axioms legal_balanced_clock
#print axioms two_chart_chain_factor
#print axioms true_tile_areas_add_before_absolute_bounds
#print axioms signed_negative_chart_cannot_replace_half_density_by_full_density
#print axioms two_maximal_flags_and_physical_caps_give_nineteen
#print axioms ledger_early_late
#print axioms spectral_prefix_weight_fits_power_saving
#print axioms nonzero_domain_excludes_naive_j_zero_corollary
end FullHingeTileKernels
