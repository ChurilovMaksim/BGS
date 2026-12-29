import Std
/-! Fixed finite bookkeeping for fourth powers and simultaneous finite test nets only. -/
namespace Bgs.UniformPulseBessel
theorem fourthCenter (x y : Int) :
    (x-y)^2*(x-y)^2=(x-y)^4 := by simp [Int.pow_succ, Int.mul_assoc]
theorem one_mean_guard (bad total tol : Nat) (h : bad*tol ≤ total) :
    2*(bad*tol) ≤ 2*total := by omega
theorem joined_net_error (center left right a b c : Nat)
    (h0 : center ≤ a) (h1 : left ≤ b) (h2 : right ≤ c) :
    left+center+right ≤ b+a+c := by omega
theorem fixed_budget_reduction (a b n : Nat) (h : a ≤ b) :
    n*(n*a) ≤ n*(n*b) := Nat.mul_le_mul_left n (Nat.mul_le_mul_left n h)
theorem complete_label_metric (a b c d : Int) :
    (a-c)-(b-d)=(a-b)-(c-d) := by omega
end Bgs.UniformPulseBessel
#print axioms Bgs.UniformPulseBessel.fourthCenter
#print axioms Bgs.UniformPulseBessel.one_mean_guard
#print axioms Bgs.UniformPulseBessel.joined_net_error
#print axioms Bgs.UniformPulseBessel.fixed_budget_reduction
#print axioms Bgs.UniformPulseBessel.complete_label_metric
