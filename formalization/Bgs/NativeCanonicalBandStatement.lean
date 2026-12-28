import Bgs.TraceStatement
import Mathlib

/-!
# The literal fixed-pin canonical two-point band

The definitions below specify the immediate canonical target in
`mathematics/open_questions.md`, section "The canonical two-point test".
They reuse `TraceStatement.UN` (fixed coupling, zero-boundary raw modular Weyl
and cat matrix), without changing its phase, kick, or normalization.
The native limit is **open**. The classical CUE expectation input is not
proved here: only its finite scalar plateau reduction and continuum weight
integral are addressed. This is not the all-order BGS criterion.
-/

open Filter Topology MeasureTheory
open scoped BigOperators

namespace Bgs.NativeCanonicalBandStatement

/-- Literal tower of odd prime powers; the limit is along n → ∞. -/
def towerDimension (n : ℕ) : ℕ := 41 ^ n

/-- The squared tent, extended by zero outside [5/4,7/4]. -/
noncomputable def weight (t : ℝ) : ℝ :=
  16 * (max (1 - 4 * |t - 3 / 2|) 0) ^ 2

/-- Complete unmarked canonical statistic with ordinary (not normalized)
matrix trace. Ico 1 (2*N) includes every clock 1 ≤ m < 2*N.
All omitted positive clocks have zero weight. -/
noncomputable def VN (N : ℕ) : ℝ :=
  (1 / (N : ℝ) ^ 2) *
    ∑ m ∈ Finset.Ico 1 (2 * N),
      weight ((m : ℝ) / (N : ℝ)) * ‖((TraceStatement.UN N) ^ m).trace‖ ^ 2

/-- OPEN proposition only; no assertion of its truth or falsity. -/
def canonicalTarget : Prop :=
  Tendsto (fun n : ℕ => VN (towerDimension n)) atTop (𝓝 (8 / 3 : ℝ))

/-- The finite CUE reference with the classical Haar input min(m,N).
No random-matrix theorem is assumed or formalized by this definition. -/
noncomputable def cueBand (N : ℕ) : ℝ :=
  (1 / (N : ℝ) ^ 2) *
    ∑ m ∈ Finset.Ico 1 (2 * N),
      weight ((m : ℝ) / (N : ℝ)) * ((min m N : ℕ) : ℝ)

/-- On the left of the support the squared tent vanishes. -/
theorem weight_zero_left {t : ℝ} (ht : t ≤ 5/4) : weight t = 0 := by
  unfold weight
  rw [abs_of_nonpos (by linarith : t - 3/2 ≤ 0)]
  rw [max_eq_right (by linarith : 1 - 4 * -(t - 3/2) ≤ 0)]
  ring

/-- On the right of the support the squared tent vanishes. -/
theorem weight_zero_right {t : ℝ} (ht : 7/4 ≤ t) : weight t = 0 := by
  unfold weight
  rw [abs_of_nonneg (by linarith : 0 ≤ t - 3/2)]
  rw [max_eq_right (by linarith : 1 - 4 * (t - 3/2) ≤ 0)]
  ring

/-- Exact finite plateau normalization; no ramp term survives in the band.
The expected Haar statistic becomes the Riemann sum of the tent divided by N. -/
theorem cueBand_eq_weight_sum {N : ℕ} (hN : 0 < N) :
    cueBand N = (1 / (N : ℝ)) *
      ∑ m ∈ Finset.Ico 1 (2*N), weight ((m : ℝ) / (N : ℝ)) := by
  have hNp : (0 : ℝ) < N := by exact_mod_cast hN
  have hsum : (∑ m ∈ Finset.Ico 1 (2*N),
      weight ((m : ℝ) / (N : ℝ)) * ((min m N : ℕ) : ℝ)) =
      ∑ m ∈ Finset.Ico 1 (2*N),
      weight ((m : ℝ) / (N : ℝ)) * (N : ℝ) := by
    apply Finset.sum_congr rfl
    intro m _
    by_cases hm : N ≤ m
    · rw [min_eq_right hm]
    · have hm' : (m : ℝ) ≤ N := by exact_mod_cast (le_of_lt (lt_of_not_ge hm))
      have hratio : (m : ℝ) / (N : ℝ) ≤ 1 :=
        (div_le_iff₀ hNp).2 (by simpa using hm')
      rw [weight_zero_left (by linarith : (m : ℝ) / (N : ℝ) ≤ 5/4)]
      simp
  rw [cueBand, hsum, ← Finset.sum_mul]
  field_simp [ne_of_gt hNp] <;> ring

/-- Continuity of the exact compactly supported tent. -/
theorem weight_continuous : Continuous weight := by
  unfold weight
  fun_prop

/-- Polynomial on the left half of the support. -/
theorem weight_left {t : ℝ} (ha : 5/4 ≤ t) (hb : t ≤ 3/2) :
    weight t = 16 * (4*t - 5)^2 := by
  unfold weight
  rw [abs_of_nonpos (by linarith : t - 3/2 ≤ 0)]
  rw [max_eq_left (by linarith : 0 ≤ 1 - 4 * -(t - 3/2))]
  ring

/-- Polynomial on the right half of the support. -/
theorem weight_right {t : ℝ} (ha : 3/2 ≤ t) (hb : t ≤ 7/4) :
    weight t = 16 * (7 - 4*t)^2 := by
  unfold weight
  rw [abs_of_nonneg (by linarith : 0 ≤ t - 3/2)]
  rw [max_eq_left (by linarith : 0 ≤ 1 - 4 * (t - 3/2))]
  ring

/-- Exact continuum CUE band mass. This is an actual interval integral
of the weight used in VN, not a standalone numerical constant check.
The support lemmas give zero outside the integration interval. -/
theorem weight_integral : ∫ t in (5/4 : ℝ)..(7/4 : ℝ), weight t = 8/3 := by
  have hint : ∀ a b : ℝ, IntervalIntegrable weight volume a b :=
    fun a b => weight_continuous.intervalIntegrable a b
  rw [← intervalIntegral.integral_add_adjacent_intervals
    (hint (5/4) (3/2)) (hint (3/2) (7/4))]
  have hleft : (∫ t in (5/4 : ℝ)..(3/2 : ℝ), weight t) = 4/3 := by
    have hcongr : (∫ t in (5/4 : ℝ)..(3/2 : ℝ), weight t) =
        ∫ t in (5/4 : ℝ)..(3/2 : ℝ), 16 * (4*t - 5)^2 := by
      apply intervalIntegral.integral_congr
      intro t ht
      rw [Set.uIcc_of_le (by norm_num : (5/4 : ℝ) ≤ 3/2)] at ht
      exact weight_left ht.1 ht.2
    rw [hcongr]
    have hd : ∀ t ∈ Set.uIcc (5/4 : ℝ) (3/2 : ℝ),
        HasDerivAt (fun x : ℝ => (4/3 : ℝ) * (4*x - 5)^3)
          (16 * (4*t - 5)^2) t := by
      intro t _
      have h := (((((hasDerivAt_id' t).const_mul (4 : ℝ)).sub_const 5).pow 3).const_mul (4/3 : ℝ))
      convert! h using 1 <;>
        (try funext x) <;> (try dsimp [id]) <;> (try norm_num) <;> ring
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd
      (by apply Continuous.intervalIntegrable; fun_prop)]
    norm_num
  have hright : (∫ t in (3/2 : ℝ)..(7/4 : ℝ), weight t) = 4/3 := by
    have hcongr : (∫ t in (3/2 : ℝ)..(7/4 : ℝ), weight t) =
        ∫ t in (3/2 : ℝ)..(7/4 : ℝ), 16 * (7 - 4*t)^2 := by
      apply intervalIntegral.integral_congr
      intro t ht
      rw [Set.uIcc_of_le (by norm_num : (3/2 : ℝ) ≤ 7/4)] at ht
      exact weight_right ht.1 ht.2
    rw [hcongr]
    have hd : ∀ t ∈ Set.uIcc (3/2 : ℝ) (7/4 : ℝ),
        HasDerivAt (fun x : ℝ => -(4/3 : ℝ) * (7 - 4*x)^3)
          (16 * (7 - 4*t)^2) t := by
      intro t _
      have h := (((((hasDerivAt_id' t).const_mul (4 : ℝ)).const_sub 7).pow 3).const_mul (-(4/3 : ℝ)))
      convert! h using 1 <;>
        (try funext x) <;> (try dsimp [id]) <;> (try norm_num) <;> ring
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd
      (by apply Continuous.intervalIntegrable; fun_prop)]
    norm_num
  rw [hleft, hright]
  norm_num

#print axioms weight_zero_left
#print axioms weight_zero_right
#print axioms cueBand_eq_weight_sum
#print axioms weight_continuous
#print axioms weight_left
#print axioms weight_right
#print axioms weight_integral

end Bgs.NativeCanonicalBandStatement
