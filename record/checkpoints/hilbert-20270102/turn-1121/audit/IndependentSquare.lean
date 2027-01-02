import Std
/-! Finite combinatorics/algebra of the grouped census. Not a formalization of Poisson kernels or Haar integration. -/
namespace Bgs.IndependentSquare
theorem multiplicity_budget (N q r : Nat) (hq:q≤N) (hr:r≤q) : (N-q)+r≤N := by omega
theorem exact_extra (N q : Nat) (hq:q≤N) : (N-q)+q=N := by omega
theorem add_same_loss (dark short shallow err : Int) (h:short-err ≤ shallow) :
    (dark+short)-err ≤ dark+shallow := by omega
theorem add_same_upper (dark short shallow err : Int) (h:shallow ≤ short+err) :
    dark+shallow≤(dark+short)+err := by omega
theorem reverse_two_pole_distance (a b : Int) : (a+b)^2-(a-b)^2=4*a*b := by grind
theorem doublet_weight_bound (a b : Int) : 4*a*b ≤ (a+b)^2 := by
  have h := Int.sq_nonneg (a-b)
  grind
theorem preserved_zero_gaps_single (N : Nat) (h: 2≤N) : N-1+1=N := by omega
#print axioms multiplicity_budget
#print axioms exact_extra
#print axioms add_same_loss
#print axioms add_same_upper
#print axioms reverse_two_pole_distance
#print axioms doublet_weight_bound
#print axioms preserved_zero_gaps_single
end Bgs.IndependentSquare
