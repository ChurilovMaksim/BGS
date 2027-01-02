import Std
/-! Exact finite causal reconstruction and lag/prediction arithmetic. No formalization of the infinite operator proof. -/
namespace Bgs.ClockWhitening
def delta (a : Int) (y : Nat → Int) (n : Nat) := y (n+1)-a*y n
def reconstruct (a x : Int) (z : Nat → Int) : Nat → Int
 | 0 => x
 | n+1 => z n + a*reconstruct a x z n
theorem causal_exact (a : Int) (f : Nat → Int) (n : Nat) :
 reconstruct a (f 0) (delta a f) n=f n := by
 induction n with
 | zero => rfl
 | succ n ih => simp only [reconstruct,ih,delta]; omega
theorem innovation_current (a : Int) (f : Nat → Int) (n : Nat) :
 delta a f n + a*f n = f (n+1) := by simp [delta]
theorem audited_double_lag (M h p q : Int) (hh: -M≤2*h ∧ 2*h≤M)
 (hp:0≤p ∧ 8*p≤M) (hq:0≤q ∧ 8*q≤M) : -M≤h+p-q ∧ h+p-q≤M := by omega
theorem old_date_strict (M k j : Int) (hk:1≤k ∧ 8*k≤M) (hj:0≤j ∧ 8*j≤M) :
 0<k+j ∧ 4*(k+j)≤M := by omega
theorem impulse_zero (f : Nat → Int) (n : Nat) (z : Nat → Int)
 (h:∀j, z j = f (j+1)) : reconstruct 0 (f 0) z n=f n := by
 cases n with
 | zero => rfl
 | succ j => simp [reconstruct,h]
theorem delayed_allpass_empty_feedthrough (f : Nat → Int) (h: f 0=0) (g : Nat → Int) :
 f 0*g 0 ≠ 1 := by simp [h]
#print axioms causal_exact
#print axioms innovation_current
#print axioms audited_double_lag
#print axioms old_date_strict
#print axioms impulse_zero
#print axioms delayed_allpass_empty_feedthrough
end Bgs.ClockWhitening

