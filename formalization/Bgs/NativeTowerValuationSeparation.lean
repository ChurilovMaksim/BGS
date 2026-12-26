import Mathlib

/-!
Arithmetic core of TRACE-1474. The valuation is supplied on a common
additive group, with its usual nonarchimedean axioms as hypotheses.
This does not formalize the native Jacobi valuation calculation,
secular-root separation, wall monodromy, or transcendence step.
-/
set_option autoImplicit false

namespace Bgs.NativeTowerValuationSeparation

open scoped BigOperators

variable {K G : Type*} [AddCommGroup K] [LinearOrder G]

/-- Unequal additive valuations give exact minimum under addition. -/
theorem value_add_of_lt (v : K → G)
    (hneg : ∀ x : K, v (-x) = v x)
    (hadd : ∀ x y : K, min (v x) (v y) ≤ v (x + y))
    {x y : K} (hxy : v x < v y) :
    v (x + y) = v x := by
  apply le_antisymm
  · by_contra! h
    have hh := hadd (x + y) (-y)
    have he : (x + y) + -y = x := by abel
    rw [he, hneg y] at hh
    exact (not_lt_of_ge hh) (lt_min h hxy)
  · simpa only [min_eq_left hxy.le] using hadd x y

/-- A finite sum with pairwise distinct valuations has the value of
one of its terms. No completeness or multiplicative structure is needed. -/
theorem exists_value_sum_eq {ι : Type*} (v : K → G)
    (hneg : ∀ x : K, v (-x) = v x)
    (hadd : ∀ x y : K, min (v x) (v y) ≤ v (x + y))
    (a : ι → K) (s : Finset ι) (hs : s.Nonempty)
    (hd : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → v (a i) ≠ v (a j)) :
    ∃ i ∈ s, v (∑ j ∈ s, a j) = v (a i) := by
  classical
  revert hs hd
  induction s using Finset.induction_on with
  | empty =>
    intro hs hd
    simp at hs
  | @insert i s hi ih =>
    intro hs hd
    by_cases hse : s.Nonempty
    · have hd' : ∀ j ∈ s, ∀ k ∈ s, j ≠ k → v (a j) ≠ v (a k) := by
        intro j hj k hk hjk
        exact hd j (Finset.mem_insert_of_mem hj) k (Finset.mem_insert_of_mem hk) hjk
      obtain ⟨j, hj, hv⟩ := ih hse hd'
      have hij : i ≠ j := by
        intro e
        exact hi (by simpa [e] using hj)
      have hne := hd i (Finset.mem_insert_self i s) j (Finset.mem_insert_of_mem hj) hij
      rw [Finset.sum_insert hi]
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · refine ⟨i, Finset.mem_insert_self i s, ?_⟩
        apply value_add_of_lt v hneg hadd
        rwa [hv]
      · refine ⟨j, Finset.mem_insert_of_mem hj, ?_⟩
        rw [add_comm (a i)]
        rw [value_add_of_lt v hneg hadd (by rwa [hv] : v (∑ k ∈ s, a k) < v (a i))]
        exact hv
    · have he : s = ∅ := Finset.not_nonempty_iff_eq_empty.mp hse
      subst s
      exact ⟨i, by simp, by simp⟩

/-- Noncancellation in a common valuation: the exact abstract arithmetic
needed after the native tower conductors have been established. -/
theorem sum_ne_zero_of_distinct_values {ι : Type*} [OrderTop G]
    (v : K → G) (hzero : v 0 = ⊤)
    (hneg : ∀ x : K, v (-x) = v x)
    (hadd : ∀ x y : K, min (v x) (v y) ≤ v (x + y))
    (a : ι → K) (s : Finset ι) (hs : s.Nonempty)
    (hfinite : ∀ i ∈ s, v (a i) ≠ ⊤)
    (hd : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → v (a i) ≠ v (a j)) :
    (∑ j ∈ s, a j) ≠ 0 := by
  obtain ⟨i, hi, hv⟩ := exists_value_sum_eq v hneg hadd a s hs hd
  intro h
  rw [h, hzero] at hv
  exact hfinite i hi hv.symm

/-- Distinct 41-conductors remain distinct after arbitrary integer shifts.
The exponents n,m here are the source-level indices minus one. No size
restriction on a,b is needed. Only the later numerator need be a unit. -/
theorem shifted_fraction_ne_of_lt {n m : ℕ} (hnm : n < m)
    (z w a b : ℤ) (hb : ¬ (41 : ℤ) ∣ b) :
    (z : ℚ) + (a : ℚ) / (40 * 41 ^ n) ≠
      (w : ℚ) + (b : ℚ) / (40 * 41 ^ m) := by
  intro h
  let d := m - n - 1
  have hm : m = n + (d + 1) := by dsimp [d]; omega
  rw [hm, pow_add] at h
  have hQ : (40 : ℚ) * 41 ^ n ≠ 0 := by positivity
  have hP : (41 : ℚ) ^ (d + 1) ≠ 0 := by positivity
  have hh : (z : ℚ) + (a : ℚ) / (40 * 41 ^ n) =
      (w : ℚ) + (b : ℚ) / ((40 * 41 ^ n) * 41 ^ (d + 1)) := by
    simpa only [mul_assoc] using h
  have hbq : (b : ℚ) = 41 ^ (d + 1) *
      ((a : ℚ) + ((z : ℚ) - (w : ℚ)) * (40 * 41 ^ n)) := by
    calc
      (b : ℚ) = ((w : ℚ) + (b : ℚ) / ((40 * 41 ^ n) * 41 ^ (d + 1))
          - (w : ℚ)) * ((40 * 41 ^ n) * 41 ^ (d + 1)) := by
        field_simp [hQ, hP] <;> first | ring | positivity
      _ = ((z : ℚ) + (a : ℚ) / (40 * 41 ^ n) - (w : ℚ)) *
          ((40 * 41 ^ n) * 41 ^ (d + 1)) := by rw [← hh]
      _ = _ := by field_simp [hQ, hP] <;> first | ring | positivity
  have hbi : b = 41 ^ (d + 1) * (a + (z - w) * (40 * 41 ^ n)) := by
    exact_mod_cast hbq
  apply hb
  refine ⟨41 ^ d * (a + (z - w) * (40 * 41 ^ n)), ?_⟩
  rw [hbi, pow_succ]
  ring

/-- Symmetric version for any two distinct source-level indices. -/
theorem shifted_fraction_ne {n m : ℕ} (hnm : n ≠ m)
    (z w a b : ℤ) (ha : ¬ (41 : ℤ) ∣ a) (hb : ¬ (41 : ℤ) ∣ b) :
    (z : ℚ) + (a : ℚ) / (40 * 41 ^ n) ≠
      (w : ℚ) + (b : ℚ) / (40 * 41 ^ m) := by
  rcases lt_or_gt_of_ne hnm with hlt | hgt
  · exact shifted_fraction_ne_of_lt hlt z w a b hb
  · exact (shifted_fraction_ne_of_lt hgt w z b a ha).symm

#print axioms value_add_of_lt
#print axioms exists_value_sum_eq
#print axioms sum_ne_zero_of_distinct_values
#print axioms shifted_fraction_ne_of_lt
#print axioms shifted_fraction_ne

end Bgs.NativeTowerValuationSeparation

