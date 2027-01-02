import Std
/-! Exact finite ingredients only. The analytic tagged cold limit and its posterior
non-atomicity are mathematical proofs in the source, not claimed formalized here. -/
namespace Bgs.ColdReplicaThreshold
theorem finite_dim_odd (l : Nat) : 3*(2*l+1)=2*(3*l+1)+1 := by omega
theorem paired_shape_total (b : Bool) :
    (if b then 2 else 1)+(if b then 1 else 2)=3 := by cases b <;> decide
theorem doubled_pair_imbalance (b : Bool) :
    (2*(if b then (2:Int) else 1)-3) = - (2*(if b then (1:Int) else 2)-3) := by cases b <;> decide
theorem paired_tag_contraction (s x y : Int) :
    s*x+(-s)*y=s*(x-y) := by grind
theorem scaled_tag_identity (u v g h a b : Int) :
    ((g-a)*u+(h-b)*v)+(a*u+b*v) = g*u+h*v := by grind
theorem two_block_posterior_factor (a b c d : Int) :
    a*c+a*d+b*c+b*d=(a+b)*(c+d) := by grind
theorem gamma_normalizer_cancel (a b s : Int) :
    (s*a)*b=(s*b)*a := by grind
theorem opposite_signs_distinct (a tail : Int) (ha : 0 < a) (ht : -a ≤ tail) :
    0 < 2*a+tail := by omega
theorem quarter_tail_gap (a t : Nat) (ha:0<a) (ht:3*t≤a) : t<a := by omega
theorem subtree_max_omits_mass (a b : Nat) (ha:0<a) (hb:0<b) : max a b<a+b := by omega
theorem binary_extend_bayes_risk (x y : Int) : (x+y)^2=x^2+2*x*y+y^2 := by grind
theorem geometric_prefix (k:Nat) : 4^(k+1)=4^k*4 := by rw [Nat.pow_succ]
#print axioms finite_dim_odd
#print axioms paired_shape_total
#print axioms doubled_pair_imbalance
#print axioms paired_tag_contraction
#print axioms scaled_tag_identity
#print axioms two_block_posterior_factor
#print axioms gamma_normalizer_cancel
#print axioms opposite_signs_distinct
#print axioms quarter_tail_gap
#print axioms subtree_max_omits_mass
#print axioms binary_extend_bayes_risk
#print axioms geometric_prefix
end Bgs.ColdReplicaThreshold
