import Std

/-! Finite combinatorial and clock guards only. The probabilistic heat law,
global integrability, limiting statistics and native BGS are not formalized here. -/
namespace Bgs.DysonPalmSharpThresholdFinite

/-- At least half the block lies in the retained interval; no more than a
quarter of the original labels fits in its low-occupancy bins. -/
theorem retained_label_mass (n low high : Nat)
    (hret : n ≤ 2 * (low + high)) (hlow : 4 * low ≤ n) :
    n ≤ 4 * high := by omega

/-- Additional labels cannot invalidate a high-bin occupancy witness. -/
theorem exterior_labels_only_help (threshold own outside : Nat) (h : threshold ≤ own) :
    threshold ≤ own + outside := by omega

/-- Summing mass bounds over disjoint blocks, a structural rather than sample-size guard. -/
def sourceMass : List (Nat × Nat) → Nat
 | [] => 0
 | (n, _) :: rest => n + sourceMass rest

def chargedMass : List (Nat × Nat) → Nat
 | [] => 0
 | (_, q) :: rest => q + chargedMass rest

theorem aggregate_disjoint_mass (xs : List (Nat × Nat))
    (h : ∀ b ∈ xs, b.1 ≤ 4 * b.2) : sourceMass xs ≤ 4 * chargedMass xs := by
  induction xs with
  | nil => simp [sourceMass, chargedMass]
  | cons b tail ih =>
    rcases b with ⟨n, q⟩
    have h₁ : n ≤ 4 * q := h (n, q) (by simp)
    have h₂ : sourceMass tail ≤ 4 * chargedMass tail :=
      ih (fun b hb => h b (by simp [hb]))
    simp only [sourceMass, chargedMass]
    omega

/-- n-dimensional retained polynomial degrees shifted m places leave n−m
available old degrees. This is not a DPP or variance theorem. -/
theorem bounded_polynomial_leak (n m : Nat) (h : m ≤ n) :
    n - (n - m) = m := by omega

/-- Rounding choice T>2L suppresses both same-sign and reflected aliases
in the real Fourier Jacobian. -/
theorem reflected_frequency_guard (T L a b : Nat)
    (hT : 2 * L < T) (ha : a ≤ L) (hb : b ≤ L) (hp : a ≥ 1) :
    0 < a + b ∧ a + b < T := by omega

/-- When q<2p−1, the signed exponent q+1−2p is strictly negative. -/
theorem strict_threshold_guard (p q : Int) (h : q < 2*p-1) :
    q+1-2*p < 0 := by omega

theorem threshold_endpoint_guard (p : Int) : (2*p-1)+1-2*p=0 := by omega

/-- A fixed-time count tail estimate at power q<3 does not take the
borderline exponent q=3 for p=2. This tests the literal integer endpoints only. -/
theorem canonical_threshold : 2 * (2 : Nat) - 1 = 3 ∧ 4 > 3 := by decide

end Bgs.DysonPalmSharpThresholdFinite
