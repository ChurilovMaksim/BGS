import Std
namespace BGS.JointTemplate

theorem affine_capped_longer (d s m : Nat) (hd : 2*d ≤ m) (hs : s ≤ m) :
    2*d+s ≤ 2*min m (s+d) := by omega

theorem cell_common_midpoint (i b r w : Int) (hi : b ≤ i) (hi' : i ≤ b+w)
    (hw : 4*w < r) (hw₀ : 0 ≤ w) :
    i < b+r/2 ∨ (r=1 ∧ i=b) := by omega

theorem cell_core_inside (i b r w : Int) (hi : b≤i) (hi' : i≤b+w)
    (hw : 5*w≤r) (hw₀ : 0≤w) :
    i+w ≤ b+2*w ∧ b+r-w ≤ i+r ∧ b+2*w≤b+r-w := by omega

theorem observed_d_prime_edge (i d e : Nat) (hi : i<d) :
    i+e < d+e := by omega

theorem chop_graph_margin (d e s collar b : Nat) (hd : d≤b) (he:e≤b)
    (hc : 2*collar≤b) (hs:3*b ≤ s) : d+e ≤ s-2*collar := by omega

theorem two_cell_residual (f0 fR f1 f2 : Int) :
    f0+(f1-f0)+(f2-f0)+(fR-f1-f2+f0)=fR := by omega

def sparsePart (zero : Int) (single : List Int) : Int :=
  zero + (single.map (fun v => v-zero)).sum

theorem arbitrary_local_interpolant (zero actual : Int) (single : List Int) :
    sparsePart zero single +
      (actual-zero-(single.map (fun v => v-zero)).sum) = actual := by
  unfold sparsePart
  omega

theorem facet_integer_strict (n t : Int) : (n < t ↔ n ≤ t-1) := by omega

theorem fixed_physical_rate_budget (r d x : Nat) (hd: 100*d<r) (hx:500*x<r) :
    100*x<r-3*d := by omega

theorem genuine_gcd_phase_dates (d e : Nat) (hd:2≤d) (he:2≤e) :
    max d e < d+e := by omega

theorem connected_phase_from_observed (d e : Nat) (u v : Nat → Int)
    (hv : ∀ n, v (n+e)=v n)
    (h : ∀ n, n<d+e → u n=v n)
    (i : Nat) (hi:i<d) : u (i+e)=u i := by
  calc
    u (i+e) = v (i+e) := h _ (by omega)
    _ = v i := hv _
    _ = u i := (h i (by omega)).symm

#print axioms affine_capped_longer
#print axioms cell_common_midpoint
#print axioms cell_core_inside
#print axioms observed_d_prime_edge
#print axioms chop_graph_margin
#print axioms two_cell_residual
#print axioms arbitrary_local_interpolant
#print axioms facet_integer_strict
#print axioms fixed_physical_rate_budget
#print axioms genuine_gcd_phase_dates
#print axioms connected_phase_from_observed
end BGS.JointTemplate
