import Mathlib

/-! Finite algebraic guards only for the short-clock determinant cancellation
and matching saddle. No analytic or quantum trace theorem is formalized here. -/

namespace Bgs.ShortClockSupertrace

theorem graphNumerator (lambda : ℝ) (h : lambda ≠ 0) :
    lambda * (1 - lambda⁻¹)^2 = lambda + lambda⁻¹ - 2 := by
  field_simp [h]
  <;> ring

theorem inverseDifference {R : Type*} [Ring R] (A B X Y : R)
    (hXA : X * A = 1) (hBY : B * Y = 1) :
    X - Y = X * (B - A) * Y := by
  calc
    X - Y = X * (B * Y) - (X * A) * Y := by rw [hBY, hXA, mul_one, one_mul]
    _ = X * (B - A) * Y := by noncomm_ring

theorem matchingInverseDifference {R : Type*} [Ring R] (B C X Y : R)
    (hX : X * (C * B - 1) = 1) (hY : (B - 1) * Y = 1) :
    X - Y = -(X * (C - 1) * B * Y) := by
  calc
    X - Y = X * ((B - 1) - (C * B - 1)) * Y :=
      inverseDifference (C * B - 1) (B - 1) X Y hX hY
    _ = -(X * (C - 1) * B * Y) := by noncomm_ring

theorem stationaryHalfDensity (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 ≤ c) :
    a * b * (c / (a * b)) = c := by
  field_simp [ne_of_gt ha, ne_of_gt hb]
  <;> ring

theorem stationarySquareRoot (a b c : ℝ) (ha : 0 < a) (hb : 0 < b) (hc : 0 ≤ c) :
    Real.sqrt (a * b) * Real.sqrt (c / (a * b)) = Real.sqrt c := by
  rw [← Real.sqrt_mul (by positivity : 0 ≤ a * b), stationaryHalfDensity a b c ha hb hc]


/-- The determinant identity at a genuine matching saddle, with finite
two-by-two matrices and exact left/right inverses. No dynamical estimate
is inferred by the identity. -/
theorem matchingDeterminant (B C X Y : Matrix (Fin 2) (Fin 2) ℝ)
    (hX : X * (C * B - 1) = 1) (hY : (B - 1) * Y = 1)
    (hB : B.det = 1) :
    (X - Y).det * (C * B - 1).det * (B - 1).det = (C - 1).det := by
  have hx : X.det * (C * B - 1).det = 1 := by
    simpa only [Matrix.det_mul, Matrix.det_one] using congrArg Matrix.det hX
  have hy : (B - 1).det * Y.det = 1 := by
    simpa only [Matrix.det_mul, Matrix.det_one] using congrArg Matrix.det hY
  have hf : Y - X = X * (C - 1) * B * Y := by
    calc
      Y - X = X * (C * B - 1) * Y - X * ((B - 1) * Y) := by
        rw [hX, hY, one_mul, mul_one]
      _ = X * (C - 1) * B * Y := by noncomm_ring
  have hs : (X - Y).det = (Y - X).det := by
    simp only [Matrix.det_fin_two, Matrix.sub_apply]
    ring
  rw [hs, hf]
  simp only [Matrix.det_mul, hB, mul_one]
  calc
    X.det * (C - 1).det * Y.det * (C * B - 1).det * (B - 1).det =
        (X.det * (C * B - 1).det) * ((B - 1).det * Y.det) * (C - 1).det := by ring
    _ = (C - 1).det := by rw [hx, hy, one_mul, one_mul]

theorem fullMarginalJetDimension :
    32*2 + Nat.choose 33 2*4 + Nat.choose 34 3*5 + Nat.choose 35 4*7 =
      (398616 : ℕ) := by decide

theorem fullMarginalJetRealDimension :
    (2 * 398616 + 31 : ℕ) < 1000000 := by decide

theorem sixthOrderChronologicalMargin (n : ℝ) (hn : 0 < n) :
    n * n * (1/n)^3 = 1/n := by
  field_simp [hn.ne'] <;> ring

#print axioms graphNumerator
#print axioms inverseDifference
#print axioms matchingInverseDifference
#print axioms stationarySquareRoot
#print axioms matchingDeterminant
#print axioms fullMarginalJetDimension
#print axioms fullMarginalJetRealDimension
#print axioms sixthOrderChronologicalMargin


open scoped BigOperators

/-- Selection positivity: arbitrary selector overlap can be paid by a
sum of nonnegative energies. The Fourier Wiener bound is not formalized. -/
theorem positiveSelectorSum {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (u : ι → ℝ) (v : κ → ι → ℝ) (a : ι → ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i)
    (h : ∀ i ∈ s, u i ≤ ∑ j ∈ t, v j i) :
    (∑ i ∈ s, u i * a i) ≤ ∑ j ∈ t, ∑ i ∈ s, v j i * a i := by
  calc
    (∑ i ∈ s, u i * a i) ≤ ∑ i ∈ s, (∑ j ∈ t, v j i) * a i := by
      exact Finset.sum_le_sum (fun i hi => mul_le_mul_of_nonneg_right (h i hi) (ha i hi))
    _ = ∑ i ∈ s, ∑ j ∈ t, v j i * a i := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [Finset.sum_mul]
    _ = ∑ j ∈ t, ∑ i ∈ s, v j i * a i := Finset.sum_comm

/-- Exact neutral signed-gap removal after a cumulative time shift. -/
theorem neutralTimeGap (d T T' : ℤ) (h : T' = T+d) :
    d + (-T') - (-T) = 0 := by omega

/-- The selected vector Gram estimate implies the adaptive Bessel cap. -/
theorem adaptiveGramCap (L s mu : ℝ) (hL : 0 < L) (hs : 0 < s)
    (h : (L*s)^2 ≤ L*s*(1+(L-1)*mu)) :
    s ≤ (1+(L-1)*mu)/L := by
  have hp : 0 < L*s := mul_pos hL hs
  have h' : (L*s)*(L*s) ≤ (L*s)*(1+(L-1)*mu) := by
    simpa only [pow_two] using h
  have hh : L*s ≤ 1+(L-1)*mu := by
    by_contra! hbad
    exact (not_lt_of_ge h') (mul_lt_mul_of_pos_left hbad hp)
  apply (le_div_iff₀ hL).2
  simpa only [mul_comm] using hh

#print axioms positiveSelectorSum
#print axioms neutralTimeGap
#print axioms adaptiveGramCap

end Bgs.ShortClockSupertrace
