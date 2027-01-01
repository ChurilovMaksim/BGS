import Std
namespace LayercakeMinEntropy
open Lean.Grind
def mass : List Int → Int := List.sum
theorem weighted_drop (a b k : Int) : (k+1)*(a-b)-k*(a-b)=a-b := by grind
theorem prefix_telescoping (a b k t : Int) :
    t-k*a+k*(a-b)=t-k*b := by grind
theorem total_variation_pair (x y : Int) :
    (x-y)*(x+y)=x^2-y^2 := by grind
theorem raised_plateau_count (k d n : Nat) (h : d≤k) :
    max d k * n=k*n := by rw [Nat.max_eq_right h]
theorem sparse_plateau_count (k d n : Nat) (h : k≤d) :
    max d k * n=d*n := by rw [Nat.max_eq_left h]
theorem endpoint_rates : 4950-2=4948 ∧ 4948<4950 ∧ 4900<4948 := by decide
theorem chain_step (a b c : Int) : (a-b)+(b-c)=a-c := by grind
#print axioms weighted_drop
#print axioms prefix_telescoping
#print axioms total_variation_pair
#print axioms raised_plateau_count
#print axioms sparse_plateau_count
#print axioms endpoint_rates
#print axioms chain_step
end LayercakeMinEntropy
