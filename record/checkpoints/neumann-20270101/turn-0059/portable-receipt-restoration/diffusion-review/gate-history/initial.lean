import Std
/-! Independent finite conditional kernels for 5042ca51.
No continuum physical input or actual extensive failure is formalized here. -/
namespace LongDiffusionConditionalFinite
open Lean.Grind
section RingIdentities
variable {R : Type} [Ring R]
theorem same_word_covariance (u v us vs x : R) :
    v*(u*x*us)*vs = (v*u)*x*(us*vs) := by grind
theorem frame_ward_transport (u j us v : R) :
    (u*j*us)*v = u*(j*(us*v)) := by grind
theorem frame_ward_split (j us v : R) :
    j*(us*v) = j*v+j*(us*v-v) := by grind
theorem scalar_slot_conjugation (g gs s x a : R)
    (h : g*s*gs=s) :
    g*(x+a*s)*gs-g*x*gs = g*a*s*gs := by grind
theorem lazy_geometric_step (x : R) (n : Nat) :
    1-x^(n+1)=(1-x^n)+x^n*(1-x) := by
  rw [pow_succ]
  grind
end RingIdentities

theorem exponent_separation (theta eta : Nat) (ht : 0<theta)
    (h : 8*theta≤eta) : 4*theta<eta ∧ 2*theta<eta := by omega
theorem strong_capture_missing (p c a b : Nat)
    (h : p-c≤a) (h' : a≤b) : p-c≤b := Nat.le_trans h h'
theorem projected_rank_budget (r r' : Nat) (h : r'≤r) :
    r'+1 ≤ r+1 := Nat.succ_le_succ h
theorem choose_quarter_mass (c₁ c₂ : Nat) (h : 50≤c₁+c₂) :
    25≤c₁ ∨ 25≤c₂ := by omega
theorem large_mass_half_capture_counterexample :
    51+49=100 ∧ 1+49=50 ∧ 2*1<51 := by decide
theorem late_one_common_time_example :
    ((2:Rat)+4+1+3)/4=5/2 ∧ (1:Rat)≤5/2 := by decide +kernel
theorem lazy_three_step_example :
    1-(3:Rat)/4*(3/4)*(3/4)≤3*(1-(3:Rat)/4) := by decide +kernel
theorem ward_linear_example :
    2*(1:Rat)/1000+8*10*(1/100000)≤1/100 := by decide +kernel
theorem scalar_addition_cap_example :
    ((99:Rat)/100*(1/1000)≤1/100) ∧ ((1:Rat)/100≤1/100) := by decide +kernel
theorem normalized_capture_example :
    ((1:Rat)/100)/((1:Rat)/2)≤(2:Rat)/100 := by decide +kernel
#print axioms same_word_covariance
#print axioms frame_ward_transport
#print axioms frame_ward_split
#print axioms scalar_slot_conjugation
#print axioms lazy_geometric_step
#print axioms exponent_separation
#print axioms strong_capture_missing
#print axioms projected_rank_budget
#print axioms choose_quarter_mass
#print axioms large_mass_half_capture_counterexample
#print axioms late_one_common_time_example
#print axioms lazy_three_step_example
#print axioms ward_linear_example
#print axioms scalar_addition_cap_example
#print axioms normalized_capture_example
end LongDiffusionConditionalFinite
