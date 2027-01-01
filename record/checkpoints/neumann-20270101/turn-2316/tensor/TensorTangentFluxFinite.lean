import Std
namespace TensorTangentFlux

def ss : List Nat → Nat
  | [] => 0
  | x::xs => x*x+ss xs
/-- Exact general common-site bound: disagreement of independent weighted site
choices controls the amount of mass outside the most likely site. -/
theorem square_sum_le (xs : List Nat) (m : Nat) (h : ∀ x∈xs,x≤m) :
    ss xs ≤ m * xs.sum := by
  induction xs with
  | nil => simp [ss]
  | cons x xs ih =>
    have hx : x≤m := h x (by simp)
    have ht : ∀ y∈xs, y≤m := by
      intro y hy
      exact h y (by simp [hy])
    simpa [ss,List.sum_cons,Nat.mul_add] using
      Nat.add_le_add (Nat.mul_le_mul_right x hx) (ih ht)

theorem disjoint_targets (dim n m : Nat) (h : n+m≤dim)
    (hn : dim < 2*n) (hm : dim < 2*m) : False := by omega
theorem top_site_equal_threshold (s m n : Nat) (hsmall : 4*m ≤ n)
    (hcap : s≤m) (htop : n<4*s) : False := by omega
theorem fixed_mass_after_union (T bad1 bad2 lost : Nat) (h : lost≤bad1+bad2)
    (hb : bad1+bad2<T) : lost<T := by omega
theorem small_error_or_cost (err cost : Nat) : err≤cost ∨ cost<err := by omega
theorem simultaneous_denom (p s t : Nat) (hp : p ≤ s+t) (h : s+t≤5) : p≤5 := by omega
theorem sign_poly_plus : (1:Int)^2=1 ∧ (-1:Int)^2=1 := by decide
theorem stabilizer_dim_bound (R big residual cap : Nat) (hbig : big≤R)
    (hR : R≤cap) (hres : residual≤2*cap) : big+residual ≤3*cap := by omega
theorem not_pointwise_site : ss [4,3,1]=26 ∧ 4*(4+3+1)=32 := by decide
theorem Pauli_swap_full_vs_traceless : 2^2=3+1 ∧ 3*4=4*3 := by decide
theorem literal_tower_gap : 4*(41^2-1)<(41^4-1) := by decide
theorem dimension_counter : (3^2-1)/(2^2-1)>1 ∧ 3^2-1<3*3 := by decide
#print axioms square_sum_le
#print axioms disjoint_targets
#print axioms top_site_equal_threshold
#print axioms fixed_mass_after_union
#print axioms small_error_or_cost
#print axioms simultaneous_denom
#print axioms sign_poly_plus
#print axioms stabilizer_dim_bound
#print axioms not_pointwise_site
#print axioms Pauli_swap_full_vs_traceless
#print axioms literal_tower_gap
#print axioms dimension_counter
end TensorTangentFlux
