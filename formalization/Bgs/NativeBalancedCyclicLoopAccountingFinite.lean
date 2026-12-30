import Lean

/-! Finite component, defect, and cycle accounting. No norm asymptotics, spectra,
Frobenius identity, or BGS statement are formalized in these constituents. -/
namespace NativeBalancedCyclicLoopAccountingFinite

theorem iterate_component_cut (c : Nat → Nat) (h : ∀ q, c (q+1) ≤ c q + 2) (q : Nat) :
    c q ≤ c 0 + 2*q := by
  induction q with
  | zero => omega
  | succ q ih =>
    have := h q
    omega

theorem cut_label_count (N q c comp k : Nat) (hN : 1 ≤ N)
    (hc : comp ≤ c + 2*q) (hq : q ≤ k) :
    N^comp * N^k ≤ (N^c * N^(3*q)) * N^(k-q) := by
  simp only [← Nat.pow_add]
  apply Nat.pow_le_pow_right (by omega)
  omega

theorem counted_occupation_degree (d occupied total : Nat)
    (h : occupied ≤ total) :
    (total-occupied)+d = (total+d)-occupied := by omega

theorem slot_power_telescoping (x : Nat) : ∀ k,
    (1+x)^k = 1 + x * ((List.range k).map (fun i => (1+x)^i)).sum := by
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    rw [List.range_succ, List.map_append, List.sum_append]
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Nat.add_zero]
    rw [Nat.pow_succ, Nat.mul_add, Nat.mul_one, Nat.mul_comm ((1+x)^k) x]
    rw [Nat.mul_add]
    omega

theorem parity_truncation (n k ell : Nat) (h : ell ≤ k) (h' : k-ell=2*n) :
    k = ell + 2*n := by omega

end NativeBalancedCyclicLoopAccountingFinite
