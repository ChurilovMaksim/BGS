import Lean
namespace Bgs.RobustDiscreteTensorFinite
/- Elementary finite mask and interpolation counting kernels; the complex
Lagrange interpolation and Bern-stein limiting comparison are written proof. -/
theorem mask_good_half (s bad good : Nat) (hs : s ≤ bad+good)
    (hb : 2*bad ≤ s) : s ≤ 2*good := by omega

theorem excluded_greedy_margin (mass cost rem : Nat) (hcost : 8*cost ≤ 3*mass)
    (hrem : mass ≤ cost+rem) (hm : 0 < mass) : 0 < rem := by omega

theorem retained_threshold_mass (xs : List Nat) (thr : Nat)
    (h : ∀ x ∈ xs, thr ≤ x) : thr*xs.length ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    simp [Nat.mul_succ]
    omega

theorem norm_product_floor (a b c d : Nat) (ha : a ≤ b) (hc : c ≤ d) :
    a*c ≤ b*d := Nat.mul_le_mul ha hc

theorem linear_interpolation_difference (a b c d : Int) :
    (a+c*b) - (a+c*d)=c*(b-d) := by
  simp [Int.mul_sub]
  omega

end Bgs.RobustDiscreteTensorFinite
