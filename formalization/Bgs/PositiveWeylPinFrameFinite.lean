import Lean

/-! Scoped finite kernels for the positive native Weyl-frame certificate. The quantum
trace identity, character orthogonality, long-clock estimates and limits are analytic
arguments in the companion proof, not claimed formalized in this module. -/
namespace Bgs.PositiveWeylPinFrameFinite

/-- In a circle with period d at least Q, all equal residues in the Q-block
are actual diagonal pairs. Applies both to full and imprimitive residue squares. -/
theorem noAliasedPair (Q d i j : Nat) (hd : Q ≤ d) (hi : i < Q) (hj : j < Q) :
    i % d = j % d ↔ i = j := by
  have h₁ : i < d := by omega
  have h₂ : j < d := by omega
  simp [Nat.mod_eq_of_lt h₁, Nat.mod_eq_of_lt h₂]

/-- Subtraction of the imprimitive square leaves its cardinality times the
same constant, without a division by the prime-power order. -/
theorem primitiveSquareMass (u v invQ : Rat) :
    (u*invQ)*(u*invQ)-(v*invQ)*(v*invQ)=(u*u-v*v)*(invQ*invQ) := by grind

/-- A nonzero primitive pair has a nonzero coordinate modulo the prime. -/
theorem primitiveCoordinate (p x y : Nat) (h : ¬ (p ∣ x ∧ p ∣ y)) :
    (¬ p ∣ x) ∨ (¬ p ∣ y) := by grind

def kernelMass : List (Rat × Rat) → Rat
  | [] => 0
  | (x,y)::zs => x*y + kernelMass zs

theorem positiveExcess (z : List (Rat × Rat)) (h : ∀ t ∈ z, 0 ≤ t.1 ∧ 0 ≤ t.2) :
    (0:Rat) ≤ kernelMass z := by
  induction z with
  | nil => simp [kernelMass]
  | cons t ts ih =>
    obtain ⟨x,y⟩ := t
    have hxy := h (x,y) (by simp)
    have ht : ∀ t ∈ ts, 0 ≤ t.1 ∧ 0 ≤ t.2 := by grind
    have hz := Rat.mul_nonneg hxy.1 hxy.2
    simp only [kernelMass]
    have hi := ih ht
    grind

/-- Nonnegative termwise error on every clock submask without assuming independence. -/
theorem submaskError (keep : Rat × Rat → Bool) (z : List (Rat × Rat))
    (h : ∀ t ∈ z, 0 ≤ t.1 ∧ 0 ≤ t.2) : kernelMass (z.filter keep) ≤ kernelMass z := by
  induction z with
  | nil => simp [kernelMass]
  | cons t ts ih =>
    obtain ⟨x,y⟩ := t
    have hxy := h (x,y) (by simp)
    have ht : ∀ t ∈ ts, 0 ≤ t.1 ∧ 0 ≤ t.2 := by grind
    have h0 := Rat.mul_nonneg hxy.1 hxy.2
    have h1 := ih ht
    cases hk : keep (x,y) <;> simp [List.filter, hk, kernelMass] <;> grind

theorem criticalBiasCalibration : (16:Rat)/2/3=8/3 ∧ (41:Rat)*(8/3)=328/3 ∧ (8:Rat)/3/41=8/123 := by grind

end Bgs.PositiveWeylPinFrameFinite
