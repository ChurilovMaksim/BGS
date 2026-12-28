import Std
/- Finite arithmetic certificates for ae93b1c7 / 15909bbd.
   The analytic holonomy gap, trace inequalities and physical code limit are not
   formalized as Lean mathlib operator statements here. -/
namespace BGS.NativeGeometricCodeTwoPositiveFinite

theorem lowerScaledSum (xs : List Nat) (d q : Nat)
    (h : ∀ x∈xs, q<d*x) : xs.length*(q+1) ≤ d*xs.sum := by
  induction xs with
  | nil => simp
  | cons x r ih =>
    have hx : q+1 ≤ d*x := h x (List.mem_cons_self ..)
    have hr := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    calc
      (x::r).length*(q+1) = r.length*(q+1)+(q+1) := by
        simp [List.length_cons,Nat.add_mul]
      _ ≤ d*r.sum + d*x := Nat.add_le_add hr hx
      _ = d*(x::r).sum := by
        simp [List.sum_cons,Nat.mul_add,Nat.add_comm]

/-- For trace-one spectra with a common integer denominator q, at most D
    entries are strictly above q/(D+1). -/
theorem traceOneThreshold (xs : List Nat) (D q : Nat)
    (mass : xs.sum≤q) (h : ∀ x∈xs, q<(D+1)*x) : xs.length≤D := by
  have hh := lowerScaledSum xs (D+1) q h
  have hu : (D+1)*xs.sum≤(D+1)*q := Nat.mul_le_mul_left _ mass
  by_cases hn : xs.length≤D
  · exact hn
  exfalso
  have hr : D+1≤xs.length := by omega
  have hl : (D+1)*(q+1)≤xs.length*(q+1) := Nat.mul_le_mul_right _ hr
  have hf : (D+1)*(q+1)≤(D+1)*q := Nat.le_trans hl (Nat.le_trans hh hu)
  rw [Nat.mul_add, Nat.mul_one] at hf
  omega

/-- Both forward and backward halves reach the prescribed finite number
    of pulses when the total length is at least twice that number. -/
theorem twoHalfLength (k c : Nat) (h : 2*c≤k) :
    c≤k/2 ∧ c≤k-k/2 := by omega

/-- Clearing a common denominator in the two-sided purity gain. -/
theorem twoSidedRankProduct (a b d c : Nat) (ha : a*d≤c) (hb : b*d≤c) :
    (a*b)*(d*d)≤c*c := by
  have z := Nat.mul_le_mul ha hb
  simpa [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] using z

/-- One complete two-positive ordinary trace costs exactly the dimension N². -/
theorem twoPositiveTracePrice (N D : Nat) :
    N^(D+2)=N^D*(N*N) := by
  rw [Nat.pow_add]
  simp [Nat.pow_succ]

/-- Equal-rank expansion at the finite half-loss checkpoint implies the
    crossing inequality for unequal ranks after padding the smaller set. -/
theorem crossingHalf (h k f : Nat) (hh : h≤k)
    (a : f≤h) (b : 2*f≤k) : h+k≤4*(h+k-2*f) := by omega

theorem commonCodeCardinality (q s k : Nat) :
    q^(s+k)=q^s*q^k := by simp [Nat.pow_add]

end BGS.NativeGeometricCodeTwoPositiveFinite
