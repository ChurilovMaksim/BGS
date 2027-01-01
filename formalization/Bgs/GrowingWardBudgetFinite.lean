import Std
/-! Exact scalar recurrences in the signed-refresh Ward and matrix-evaluation
budgets, and arithmetic constants for the broad one-winding interval. -/
namespace Bgs.GrowingWardBudgetFinite

def ward (q e x : Nat) : Nat → Nat
 | 0 => x
 | j+1 => q*(ward q e x j+e)

theorem ward_budget (q e x j : Nat) (hq : 2≤q) :
  ward q e x j+2*e ≤ q^j*(x+2*e) := by
  induction j with
  | zero => simp [ward]
  | succ j ih =>
    have he := Nat.mul_le_mul_right e hq
    have hi := Nat.mul_le_mul_left q ih
    simp only [ward, Nat.pow_succ]
    grind

def leaves (n base : Nat) : Nat → Nat
 | 0 => base
 | j+1 => n*leaves n base j

theorem shared_child_dag (n base j : Nat) : leaves n base j=n^j*base := by
  induction j with
  | zero => simp [leaves]
  | succ j ih => simp only [leaves,ih,Nat.pow_succ]; grind

/-- K=8(d+10), measured core length h≥K log_lambda N−O(1),
log(4)/log(lambda)>3/4. The central exponential has strict slack. -/
theorem common_core_slack (d : Nat) : 6*(d+10) > 4*(d+8) := by omega

theorem dyadic_mix_slack (d : Nat) : 3*(d+8) > 2*d+5 := by omega

/-- Local exact index p^l divisibility notation uses ordinary tensor products. -/
theorem divisorSum (q m : Int) (xs : List Int) :
     (xs.map (fun k => q*k)).sum + q*m = q*(xs.sum+m) := by
  induction xs with
  | nil => simp
  | cons k ks ih => simp only [List.map_cons,List.sum_cons]; grind

end Bgs.GrowingWardBudgetFinite
