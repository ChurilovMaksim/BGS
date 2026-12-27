import Mathlib.Tactic

/-! Finite real inequalities used by the approximate character argument
in TRACE-1165. The Fourier expansion, Parseval identity and complex
phase recovery are external inputs, not asserted formalized here. -/

open scoped BigOperators

namespace Bgs.LegacyBispectrumWeightedCharacter

/-- A convex average at least c has at least one constituent at least c.
Applied to Fourier weights, this selects the approximate character
after the Fourier and Parseval identities have been established. -/
theorem weighted_selection {ι : Type*} (s : Finset ι)
    (w a : ι → ℝ) (c : ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (hsum : ∑ i ∈ s, w i = 1)
    (hmean : c ≤ ∑ i ∈ s, w i * a i) :
    ∃ i ∈ s, c ≤ a i := by
  have hp : ∃ i ∈ s, 0 < w i := by
    by_contra! hn
    have hz : (∑ i ∈ s, w i) ≤ 0 := Finset.sum_nonpos hn
    linarith
  obtain ⟨j, hj, hjpos⟩ := hp
  by_contra! hn
  have hlt : (∑ i ∈ s, w i * a i) < ∑ i ∈ s, w i * c := by
    apply Finset.sum_lt_sum
    · intro i hi
      exact mul_le_mul_of_nonneg_left (le_of_lt (hn i hi)) (hw i hi)
    · exact ⟨j, hj, mul_lt_mul_of_pos_left (hn j hj) hjpos⟩
  rw [← Finset.sum_mul, hsum, one_mul] at hlt
  linarith

/-- The real denominator in the wrapped, bandwidth-independent error
bound is positive precisely under the stated small-defect hypothesis.
This includes the quantitative division step, not its phase inputs. -/
theorem wrapped_error_bound {δ x u : ℝ}
    (hδ : 0 ≤ δ) (hsmall : 2 * δ^2 < 1)
    (hx : 0 ≤ x) (hu : 1 - 2 * δ^2 ≤ u)
    (hprod : x * u ≤ 2 * δ) :
    x ≤ (2 * δ) / (1 - 2 * δ^2) := by
  have hd : 0 < 1 - 2 * δ^2 := by linarith
  apply (le_div_iff₀ hd).2
  exact le_trans (mul_le_mul_of_nonneg_left hu hx) hprod

/-- Squared modulus error controls modulus error away from zero. -/
theorem modulus_difference_bound {a b μ ε : ℝ}
    (hμ : 0 < μ) (ha : μ ≤ a) (hb : μ ≤ b)
    (hε : |a^2 - b^2| ≤ ε) :
    |a-b| ≤ ε / (2*μ) := by
  have hsum : 0 ≤ a+b := by linarith
  have hfactor : a^2-b^2 = (a-b)*(a+b) := by ring
  rw [hfactor, abs_mul, abs_of_nonneg hsum] at hε
  apply (le_div_iff₀ (by linarith : 0 < 2*μ)).2
  exact le_trans (mul_le_mul_of_nonneg_left (by linarith : 2*μ ≤ a+b) (abs_nonneg _)) hε

end Bgs.LegacyBispectrumWeightedCharacter

#print axioms Bgs.LegacyBispectrumWeightedCharacter.weighted_selection
#print axioms Bgs.LegacyBispectrumWeightedCharacter.wrapped_error_bound
#print axioms Bgs.LegacyBispectrumWeightedCharacter.modulus_difference_bound
