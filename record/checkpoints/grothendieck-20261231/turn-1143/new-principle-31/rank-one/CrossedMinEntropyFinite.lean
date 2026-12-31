import Mathlib
/-! Scalar probability bounds backing the sequential-readout proof.
No projective measurement, quantum map, Gibbs asymptotic or native theorem formalized. -/
namespace CrossedMinEntropyFinite

theorem success_lower (s q : ℝ) (_hs : 0 ≤ s)
    (hq : 0 ≤ q) (h : 1-s ≤ q) : 1-2*s ≤ q^2 := by
  by_cases h1 : 1-s ≤ 0
  · nlinarith
  · have hs1 : 0 ≤ 1-s := le_of_lt (lt_of_not_ge h1)
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (add_nonneg hq hs1), sq_nonneg s]

theorem dimension_atom_bound {ι : Type} (s : Finset ι) (p a b : ι → ℝ)
    (q r : ℝ) (hp : ∀ i ∈ s, p i ≤ q)
    (ha : ∀ i ∈ s, 0 ≤ a i) (hab : ∀ i ∈ s, a i ≤ b i)
    (hq : 0 ≤ q) (hb : ∑ i ∈ s, b i = r) :
    ∑ i ∈ s, p i*a i ≤ q*r := by
  calc
    ∑ i ∈ s, p i*a i ≤ ∑ i ∈ s, q*a i :=
      Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_right (hp i hi) (ha i hi))
    _ ≤ ∑ i ∈ s, q*b i :=
      Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_left (hab i hi) hq)
    _ = q*r := by rw [← Finset.mul_sum,hb]

theorem mismatch_forces_deviation (a b c delta : ℝ)
    (h : delta ≤ a+b+c) (hc : c ≤ delta/4) (hd : 0 ≤ delta) :
    delta/4 ≤ max a b := by
  have ha := le_max_left a b
  have hb := le_max_right a b
  linarith

theorem rank_from_success (p q r : ℝ) (hp : 0 < p) (h : q ≤ r*p) :
    q/p ≤ r := (div_le_iff₀ hp).mpr h

#print axioms success_lower
#print axioms dimension_atom_bound
#print axioms mismatch_forces_deviation
#print axioms rank_from_success
end CrossedMinEntropyFinite
