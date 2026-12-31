import Mathlib.LinearAlgebra.Matrix.ConjTranspose
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Coordinate Bell contraction, matrix isometry, scalar Gram bounds and true finite
   scheduling kernels from the manuscript. A Lean proof of propagation is not asserted. -/
namespace BGS.NativePermutationEdgeSpanFinite
open scoped Matrix BigOperators
open Matrix
theorem partialBellIndex {n : ℕ} (X Y : Matrix (Fin n) (Fin n) ℂ) (i j : Fin n) :
    (∑ u, star (X u j) * Y u i) =
      (Y.transpose * X.map star) i j := by
    simp [Matrix.mul_apply, mul_comm]

theorem partialBellNormalized {n : ℕ} (x : ℂ) (X Y : Matrix (Fin n) (Fin n) ℂ)
    (i j : Fin n) :
    (∑ u, x * (star (X u j) * Y u i)) =
      x * (Y.transpose * X.map star) i j := by
    rw [← Finset.mul_sum, partialBellIndex]

theorem productMatrixIsometry {n : ℕ} (A B : Matrix (Fin n) (Fin n) ℂ)
    (ha : Aᴴ * A = 1) (hb : Bᴴ * B = 1) : (A*B)ᴴ*(A*B)=1 := by
    calc
      (A*B)ᴴ*(A*B) = Bᴴ*(Aᴴ*A)*B := by
        rw [Matrix.conjTranspose_mul]; simp [Matrix.mul_assoc]
      _ = 1 := by rw [ha, Matrix.mul_one, hb]

theorem sharedBellUnitary {n : ℕ} (X Y : Matrix (Fin n) (Fin n) ℂ)
    (hx : (X.map star)ᴴ * (X.map star) = 1)
    (hy : Y.transposeᴴ * Y.transpose = 1) :
    (Y.transpose * X.map star)ᴴ*(Y.transpose * X.map star)=1 :=
  productMatrixIsometry _ _ hy hx

theorem physicalUnitaryRecoupling {n : ℕ} (X Y : Matrix (Fin n) (Fin n) ℂ)
    (hx : Xᴴ * X = 1) (hy : Y * Yᴴ = 1) :
    (Y.transpose * X.map star)ᴴ * (Y.transpose * X.map star) = 1 := by
    apply sharedBellUnitary
    · have h := congrArg Matrix.transpose hx
      rw [Matrix.transpose_mul, Matrix.conjTranspose_transpose, Matrix.transpose_one] at h
      have hh : (X.map star)ᴴ = X.transpose := by
        ext i j
        simp [Matrix.conjTranspose_apply]
      rw [hh]
      exact h
    · have h := congrArg Matrix.transpose hy
      rw [Matrix.transpose_mul, Matrix.conjTranspose_transpose, Matrix.transpose_one] at h
      simpa [Matrix.transpose_conjTranspose] using h

theorem scalarGramTwoRanges (x y d : ℝ) (hd : 0 ≤ d) :
    (1-d)*(x^2+y^2) ≤ x^2+y^2-2*d*x*y := by
    nlinarith [mul_nonneg hd (sq_nonneg (x-y))]

theorem scalarGramSchurUpper (x y d : ℝ) (hd : 0 ≤ d) :
    x^2+y^2+2*d*x*y ≤ (1+d)*(x^2+y^2) := by
    nlinarith [mul_nonneg hd (sq_nonneg (x-y))]

theorem spanLowerAfterOverlap (a M d : ℝ) (hd : d<1)
    (h : (1-d)*a ≤ M) : a ≤ M/(1-d) := by
    apply (le_div_iff₀ (by linarith : 0 < 1-d)).mpr
    simpa [mul_comm] using h

theorem baselineChoice (a low eps : ℝ) (c : ℝ)
    (hl : low ≤ 1 - c) (he : eps ≤ c/8) (ha : a ≤ c/8) :
    low + eps + a ≤ 1 - 3*c/4 := by linarith

theorem distributionOfLowWindowClasses (x y k r : ℕ) (h : r<k)
    (h2 : y=x*k+r) : x*k≤y ∧ y<(x+1)*k := by
    rw [h2,Nat.add_mul,Nat.one_mul];omega

theorem chronoCeilBudget (m h t : ℕ) (hm : t < h) :
    m*h+t < (m+1)*h := by rw [Nat.add_mul,Nat.one_mul];omega

theorem residualHalf (q z e : ℝ) (hq : q ≤ z+e) (he : e≤q/2) :
    q/2 ≤ z := by linarith

theorem exactOrbitScalarPreserved (A : Type) (f : A → A) (v : A) (h : f v=v)
    (k : ℕ) : f^[k] v=v := Function.iterate_fixed h k
end BGS.NativePermutationEdgeSpanFinite
