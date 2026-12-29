import Std
/-! Exact finite summation-by-parts hinge and prefix witnesses, not the analytic frame estimate. -/
namespace Bgs.MultirankGram
theorem crossing_hinge (x y t : Int) (h : x ≤ y) : max (x-t) 0 ≤ max (y-t) 0 := by omega
theorem prefix_differences (a b c d : Int) (h : a ≤ b) (h' : c ≤ d) :
    a+c ≤ b+d := by omega
theorem sorted_partial_weight (w n k c : Nat) (hw : w ≤ c*n) (hk : w ≤ c*k) :
    w ≤ c*(min n k) := by
  by_cases h : n ≤ k
  · simpa [Nat.min_eq_left h] using hw
  · have h' : k ≤ n := by omega
    simpa [Nat.min_eq_right h'] using hk
theorem abel_two_weights (x y a b : Nat) (hx : y ≤ x) :
    x*a+y*b = (x-y)*a+y*(a+b) := by
  have hh : x=(x-y)+y := by omega
  calc
    x*a+y*b = ((x-y)+y)*a+y*b := by conv => lhs; lhs; lhs; rw [hh]
    _ = (x-y)*a+y*(a+b) := by simp [Nat.add_mul, Nat.mul_add, Nat.add_assoc]
end Bgs.MultirankGram
#print axioms Bgs.MultirankGram.crossing_hinge
#print axioms Bgs.MultirankGram.prefix_differences
#print axioms Bgs.MultirankGram.sorted_partial_weight
#print axioms Bgs.MultirankGram.abel_two_weights
