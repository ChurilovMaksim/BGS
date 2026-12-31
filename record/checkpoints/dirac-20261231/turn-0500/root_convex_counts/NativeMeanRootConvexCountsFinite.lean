import Lean
set_option warningAsError true
namespace NativeMeanRootConvexCountsFinite
theorem successor_inside_iff (i k m : Nat) :
    i+k < m ↔ i < m-k := by omega
theorem no_successor_if_short (i k m : Nat) (h : m≤k) :
    ¬ i+k<m := by omega
theorem stop_loss_positive_iff (j m : Nat) :
    0<m-j ↔ j<m := by omega
theorem stop_loss_step (j m : Nat) (h : j<m) :
    (m+1)-j = (m-j)+1 := by omega
theorem convex_pair_sign (a b k l : Int) (h : a ≤ b) (hk : l ≤ k) :
    (a-b)*(k-l)≤0 := Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)
theorem pair_covariance_identity (a b k l : Int) :
    (a-b)*k + (b-a)*l = (a-b)*(k-l) := by grind
theorem convex_tail_finite (m r : Nat) (h : r≤m) :
    m≤2*(m-r/2) := by omega
theorem at_least_quarter (r good small qual : Nat)
    (h : good=small+qual) (hg : r≤2*good) (hs : 4*small≤r) :
    r≤4*qual := by omega
theorem choose_two_diff (n : Int) :
    (n+1)*n - n*(n-1) = 2*n := by grind
end NativeMeanRootConvexCountsFinite
