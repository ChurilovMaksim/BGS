import Std
/-! Finite incidence, prefix recursion, and budget arithmetic only. -/
namespace Bgs.W6ImmutableAddress

/-- More than t live columns per protected row and ≤t incidences per column force strictly fewer rows. -/
theorem fewerProtectedRows {r f t : Nat} (hf : 0 < f) (h : r*(t+1)≤f*t) : r < f := by
  by_cases hh : r < f
  · exact hh
  · have hfr : f ≤ r := by omega
    have bound := Nat.mul_le_mul_right (t+1) hfr
    simp only [Nat.mul_add,Nat.mul_one] at h bound
    omega

/-- Absolute-error numerators weighted by 2^j obey the integer dyadic recurrence. -/
def numBudget (t : Nat) : Nat → Nat
  | 0 => 0
  | j+1 => numBudget t j + (2^j)*2*t

theorem dyadicBudget (t j : Nat) : numBudget t j+2*t=2^j*(2*t) := by
  induction j with
  | zero => simp [numBudget]
  | succ j ih =>
    rw [numBudget,Nat.pow_succ]
    calc
      numBudget t j + 2^j*2*t + 2*t = (numBudget t j+2*t) + 2^j*(2*t) := by rw [Nat.mul_assoc]; omega
      _ = 2^j*(2*t) + 2^j*(2*t) := by rw [ih]
      _ = 2^j*2*(2*t) := by rw [Nat.mul_assoc]; simp [Nat.two_mul,Nat.mul_add]

/-- One complete rank-interval proof can be added over a disjoint prefix decomposition. -/
theorem prefixAccum (xs : List Nat) (t : Nat) (h: ∀ x ∈ xs, x≤t) : xs.sum≤xs.length*t := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx:=h x (by simp)
    have ht:=ih (fun u hu => h u (by simp [hu]))
    simp [Nat.succ_mul];omega

/-- Scaled (integer) positive slack in both exponential budgets survives addition of a
smaller linear overhead. Neither a probabilistic nor an asymptotic axiom is assumed. -/
theorem fieldBudget {mu2 nu alpha b c extra : Nat}
    (hcubic : 2*c+3*alpha+6*b+2*extra ≤ mu2)
    (hcross : c+alpha+2*b+extra ≤ nu) :
    2*(c+extra)+3*alpha+6*b≤mu2 ∧ (c+extra)+alpha+2*b≤nu := by omega

end Bgs.W6ImmutableAddress
#print axioms Bgs.W6ImmutableAddress.fewerProtectedRows
#print axioms Bgs.W6ImmutableAddress.dyadicBudget
#print axioms Bgs.W6ImmutableAddress.prefixAccum
#print axioms Bgs.W6ImmutableAddress.fieldBudget
