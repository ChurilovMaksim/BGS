import Lean

/-! Finite algebraic/rejection layer only. The analytic heat kernel, continuum
limit, Brownian SDE, and infinite sine point process are proved in prose. -/
namespace Bgs.UniversalJointDyson

def sm : List Int → Int
  | [] => 0
  | a::r => a+sm r

theorem sum_nonpos (xs : List Int) (h : ∀ x ∈ xs, x≤0) : sm xs≤0 := by
  induction xs with
  | nil => simp [sm]
  | cons a r ih =>
    have ha := h a (by simp)
    have hr := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
    simp only [sm]; omega

/-- Cross-packet directions dissipate regardless of the free additive centers. -/
theorem ordered_pair_dissipation (u v fu fv : Int)
    (h : u≤v ∧ fv≤fu ∨ v≤u ∧ fu≤fv) : (u-v)*(fu-fv)≤0 := by
  rcases h with h | h
  · exact Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)
  · exact Int.mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega)

theorem sum_le_two_per_atom (xs : List Int) (h : ∀ x ∈ xs, x≤2) :
    sm xs≤2*(xs.length : Int) := by
  induction xs with
  | nil => simp [sm]
  | cons a r ih =>
    have ha := h a (by simp)
    have hr := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
    simp [sm] at *; omega

theorem lifted_replication_drift (cross intra : List Int)
    (h : ∀ x ∈ cross, x≤0) (k : ∀ x ∈ intra, x≤2) :
    sm cross+sm intra≤2*(intra.length : Int) := by
  have h0 := sum_nonpos cross h; have h1 := sum_le_two_per_atom intra k; omega

theorem two_transport_budgets (noise drift total t n : Nat)
    (h : total≤noise+drift) (hn : noise*n≤t) (hd : drift*n≤t) : total*n≤2*t := by
  have hh := Nat.mul_le_mul_right n h
  rw [Nat.add_mul] at hh; omega

theorem positive_disk_angular_slope (D B M : Int)
    (h : (M-D)*(M-D)+B*B≤M*M) : D*D+B*B≤2*M*D := by grind

theorem halo_transport_budget (actual bad outside limit : Nat)
    (h : actual≤bad+outside) (he : outside≤limit) : actual≤bad+limit := by omega

theorem regular_window_error (whole vac high bad bulk : Nat)
    (h : whole≤vac+high+bad+bulk) (a b c d : Nat) (hv : vac≤a) (hh : high≤b)
    (hb : bad≤c) (hp : bulk≤d) : whole≤a+b+c+d := by omega

theorem clipping_leaves_margin (rise clip t : Int) (h : 2*t≤rise) (hl : clip≤t) :
    t≤rise-clip := by omega

theorem connector_minimum_controls (edge1 edge2 inside floor : Int)
    (h1 : floor≤edge1) (h2 : floor≤edge2) (h : min edge1 edge2≤inside) : floor≤inside := by omega

theorem no_seam_double_count (winding line : Int) (h : winding≤0) : winding+line≤line := by omega

#print axioms sum_nonpos
#print axioms ordered_pair_dissipation
#print axioms sum_le_two_per_atom
#print axioms lifted_replication_drift
#print axioms two_transport_budgets
#print axioms positive_disk_angular_slope
#print axioms halo_transport_budget
#print axioms regular_window_error
#print axioms clipping_leaves_margin
#print axioms connector_minimum_controls
#print axioms no_seam_double_count
end Bgs.UniversalJointDyson
