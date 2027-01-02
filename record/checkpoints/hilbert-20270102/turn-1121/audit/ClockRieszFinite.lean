import Std
/-! Finite positive-convolution, witness, and bandwidth counterparts only. -/
namespace Bgs.ClockRiesz
def ps (f : Nat → Nat) : Nat → Nat
 | 0 => 0
 | n+1 => ps f n + f n
theorem summand_le (f : Nat → Nat) (n i : Nat) (hi : i<n) : f i ≤ ps f n := by
  induction n with
  | zero => omega
  | succ n ih =>
    simp only [ps]
    by_cases h : i=n
    · subst i; omega
    · have h' := ih (by omega); omega
theorem positive_convolution (n : Nat) (f g : Nat → Nat) (shift : Nat → Nat)
    (h : ∃ i, i<n ∧ 0 < f i ∧ 0 < g (shift i)) :
    0 < ps (fun i => f i * g (shift i)) n := by
  obtain ⟨i,hi,hf,hg⟩ := h
  have hh : 0 < f i * g (shift i) := Nat.mul_pos hf hg
  have hb := summand_le (fun i => f i * g (shift i)) n i hi
  omega
theorem retained_positive_summand (a b : Nat) (h:0<a) : 0<a+b := by omega
theorem lower_after_perturbation (floor eps val actual : Int) (hf:2*eps≤floor)
    (hv:floor≤val) (ha:val-eps≤actual) : floor≤2*actual := by omega
theorem span_count (M span t : Nat) (h:span≤M) (ht:t≤span+1) : t≤M+1 := by omega
theorem jackson_degree_bound (M h : Nat) (hh:2*h≤M) : 2*(h-1)≤M := by omega
theorem arc_floor_after_error (signal err omega : Int) (h:2*err≤signal)
     (a:signal-err≤omega) : signal≤2*omega := by omega
#print axioms summand_le
#print axioms positive_convolution
#print axioms retained_positive_summand
#print axioms lower_after_perturbation
#print axioms span_count
#print axioms jackson_degree_bound
#print axioms arc_floor_after_error
end Bgs.ClockRiesz

