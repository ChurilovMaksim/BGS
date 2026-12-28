import Std

/-! Scoped finite kernels for the native fixed-alphabet quantum bulk law.
They do not formalize smooth Egorov, the classical group, or the limiting spectral law. -/
namespace Bgs.NativeFixedAlphabetQuantumRegularBulkFinite

/-- After multiplication by 3 this is exactly the chronological projector
loss comparison. The two unused squares make the bound explicit. -/
theorem chronologicalLossComparison (a b : Int) :
    a^2+(a+b)^2 ≤ 3*(a^2+b^2) := by
  have ha := Int.sq_nonneg (a-b)
  have hb := Int.sq_nonneg b
  have hi : 3*(a^2+b^2) - (a^2+(a+b)^2) = (a-b)^2+b^2 := by grind
  omega

/-- Threshold count of integer-coded eigenvalues; after homogeneous rescaling
this is the corresponding finite rational threshold test. -/
def above (t : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (if t ≤ x then 1 else 0)+above t xs

theorem finiteMomentMass (t n : Nat) (xs : List Nat) :
    above t xs * t^n ≤ (xs.map (fun x => x^n)).sum := by
  induction xs with
  | nil => simp [above]
  | cons a xs ih =>
    by_cases h : t ≤ a
    · simp only [above, if_pos h, List.map_cons, List.sum_cons, Nat.add_mul, Nat.one_mul]
      exact Nat.add_le_add (Nat.pow_le_pow_left h n) ih
    · simp only [above, if_neg h, List.map_cons, List.sum_cons, Nat.zero_add]
      omega

/-- Floor for a weighted sum off the scalar Weyl coefficient. -/
def wsum : List (Nat × Nat) → Nat
  | [] => 0
  | x :: xs => x.1*x.2 + wsum xs

def mass : List (Nat × Nat) → Nat
  | [] => 0
  | x :: xs => x.2 + mass xs

theorem nonzeroWeylWeights (t : Nat) (xs : List (Nat × Nat))
    (h : ∀u ∈ xs, t ≤ u.1) : t*(mass xs) ≤ wsum xs := by
  induction xs with
  | nil => simp [wsum,mass]
  | cons a xs ih =>
    have h₀ : t ≤ a.1 := h a (by simp)
    have h₁ : ∀u ∈ xs, t ≤ u.1 := by
      intro u hu; exact h u (by simp [hu])
    simp only [mass,wsum,Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right a.2 h₀) (ih h₁)

/-- A finite return counter sums one contribution for each relation and may
drop all others. The values on relations do not have to have the same sign. -/
theorem phasedReturnTriangle (xs : List (Int × Bool))
    (h : ∀ u ∈ xs, u.1 ≤ (if u.2 then 1 else 0)) :
    (xs.map Prod.fst).sum ≤ (xs.map (fun u => if u.2 then (1:Int) else 0)).sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have h₀ := h a (by simp)
    have h₁ : ∀u ∈ xs, u.1 ≤ (if u.2 then 1 else 0) := by
      intro u hu; exact h u (by simp [hu])
    simp only [List.map_cons, List.sum_cons]
    exact Int.add_le_add h₀ (ih h₁)

end Bgs.NativeFixedAlphabetQuantumRegularBulkFinite
#print axioms Bgs.NativeFixedAlphabetQuantumRegularBulkFinite.chronologicalLossComparison
#print axioms Bgs.NativeFixedAlphabetQuantumRegularBulkFinite.finiteMomentMass
#print axioms Bgs.NativeFixedAlphabetQuantumRegularBulkFinite.nonzeroWeylWeights
#print axioms Bgs.NativeFixedAlphabetQuantumRegularBulkFinite.phasedReturnTriangle
