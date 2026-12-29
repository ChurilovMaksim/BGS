import Mathlib.Tactic

namespace BGS.NativeAllTimeChargeOccupancyFinite
open Finset

/-- The full scalar Gram-row summation for arbitrary block vectors.
The hypotheses are exactly the diagonal norm and off-diagonal Cauchy bounds. -/
theorem blockGram {ι : Type*} [Fintype ι] [DecidableEq ι]
    (w : ι → ℝ) (g : ι → ι → ℝ) (l : ℝ) (hl : 0 ≤ l)
    (hd : ∀ i, g i i ≤ w i ^ 2)
    (ho : ∀ i j, i ≠ j → g i j ≤ l * (w i * w j)) :
    ∑ i, ∑ j, g i j ≤ (1 + ((Fintype.card ι : ℝ)-1)*l) * ∑ i, w i ^ 2 := by
  calc
    _ ≤ ∑ i, ∑ j, ((if j=i then (1-l)*w i ^ 2 else 0) +
                    (l/2)*(w i ^ 2 + w j ^ 2)) := by
      apply sum_le_sum; intro i _; apply sum_le_sum; intro j _
      by_cases h : j=i
      · subst j; simp only [ite_true, eq_self]; nlinarith [hd i]
      · simp only [if_neg h, zero_add]
        calc g i j ≤ l*(w i*w j) := ho i j (Ne.symm h)
             _ ≤ _ := by nlinarith [mul_nonneg hl (sq_nonneg (w i-w j))]
    _ = _ := by
      simp only [sum_add_distrib, sum_ite_eq', mem_univ, if_true, mul_add,
        sum_const, card_univ, nsmul_eq_mul, ← mul_sum]
      ring

/-- Geometric error floor for the *actual* selected history; no assumption
of conditional independence of successive successful predictions. -/
theorem selectedPath (b δ : ℝ) (hb : 0 ≤ b) (p : ℕ → ℝ)
    (h0 : p 0 ≤ 1) (hs : ∀ t, p (t+1) ≤ b*p t+δ) (r : ℕ) :
    p r ≤ b^r + δ * ∑ i ∈ range r, b^i := by
  induction r with
  | zero => simpa using h0
  | succ n ih =>
    calc p (n+1) ≤ b*p n+δ := hs n
         _ ≤ b*(b^n + δ*∑ i ∈ range n, b^i)+δ := by gcongr
         _ = _ := by
           rw [pow_succ, sum_range_succ']
           simp only [pow_zero, pow_succ, ← sum_mul]
           ring

/-- Grouped error mass summed once over all cells, scaled tracial weights. -/
theorem noListTariff {ι : Type*} [Fintype ι] (err paid : ι → ℝ)
    (h : ∀ j, paid j ≤ err j) : ∑ j, paid j ≤ ∑ j, err j :=
  sum_le_sum fun j _ => h j

/-- Positive prefix comparison for a translated averaging interval. -/
theorem anchoredMargin (e pre cap S c : ℝ) (h : e ≤ pre)
    (hp : pre ≤ (1+c)*S*cap) (hs : 0<S) : e/S ≤ (1+c)*cap := by
  apply (div_le_iff₀ hs).mpr; nlinarith

/-- The shared date may entirely determine every later outcome. -/
theorem reusedDate (n d t u : ℤ) (same : d=u) : n+(t+1)*d=(n+t*d)+u := by
  rw [←same]; ring

end BGS.NativeAllTimeChargeOccupancyFinite
#print axioms BGS.NativeAllTimeChargeOccupancyFinite.blockGram
#print axioms BGS.NativeAllTimeChargeOccupancyFinite.selectedPath
#print axioms BGS.NativeAllTimeChargeOccupancyFinite.noListTariff
#print axioms BGS.NativeAllTimeChargeOccupancyFinite.anchoredMargin
#print axioms BGS.NativeAllTimeChargeOccupancyFinite.reusedDate
