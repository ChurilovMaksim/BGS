import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Matrix.Mul
import Mathlib.Tactic

namespace Bgs.NativeCoherentHistoryReversibilityFrameFinite

/-- Ordered noncommutative products, with the newest factor on the left. -/
def productB {S : Type*} [Semiring S] : List (S × S) → S
  | [] => 1
  | (r,e) :: xs => productB xs * (r+e)

def productE {S : Type*} [Semiring S] : List (S × S) → S
  | [] => 1
  | (_,e) :: xs => productE xs * e

/-- Sum of terms indexed by the first non-error factor (from the right). -/
def firstRankPart {S : Type*} [Semiring S] : List (S × S) → S
  | [] => 0
  | (r,e) :: xs => productB xs * r + firstRankPart xs * e

theorem orderedFirstRankTelescope {S : Type*} [Semiring S] (xs : List (S × S)) :
    productB xs = firstRankPart xs + productE xs := by
  induction xs with
  | nil => simp [productB, firstRankPart, productE]
  | cons a xs ih =>
    rcases a with ⟨r,e⟩
    simp only [productB, firstRankPart, productE]
    rw [mul_add]
    conv_lhs => rhs; rw [ih, add_mul]
    rw [add_assoc]

/-- Cartesian summation of a squared error product, without cardinality factor. -/
theorem cartesianResidual {ι κ : Type*} (s : Finset ι) (t : Finset κ)
    (g : ι → κ → ℝ) (u : ι → ℝ) (v : κ → ℝ)
    (h : ∀ i ∈ s, ∀ j ∈ t, g i j ≤ u i * v j) :
    (∑ i ∈ s, ∑ j ∈ t, g i j) ≤ (∑ i ∈ s, u i) * (∑ j ∈ t, v j) := by
  calc
    (∑ i ∈ s, ∑ j ∈ t, g i j) ≤ ∑ i ∈ s, ∑ j ∈ t, u i * v j := by
      exact Finset.sum_le_sum (fun i hi => Finset.sum_le_sum (fun j hj => h i hi j hj))
    _ = _ := by simp only [← Finset.mul_sum, ← Finset.sum_mul]

/-- A nonzero target fidelity forces the heralded probability into the residual budget. -/
theorem heraldedMargin (x y a b : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (_ha : 0 ≤ a) (_hb : 0 < b) (hb1 : b ≤ 1) (hab : 2*a ≤ b)
    (h : b*x ≤ a*x + (1+a)*y) : b*x ≤ 3*y := by
  have hax : 2*a*x ≤ b*x := mul_le_mul_of_nonneg_right hab hx
  have hay : 2*a*y ≤ y := by
    simpa using mul_le_mul_of_nonneg_right (le_trans hab hb1) hy
  nlinarith

theorem heraldedSquared (x y a b : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (ha : 0 ≤ a) (hb : 0 < b) (hb1 : b ≤ 1) (hab : 2*a ≤ b)
    (h : b*x ≤ a*x + (1+a)*y) : b^2*x^2 ≤ 9*y^2 := by
  have h1 := heraldedMargin x y a b hx hy ha hb hb1 hab h
  have h2 : 0 ≤ b*x := mul_nonneg hb.le hx
  nlinarith [mul_nonneg (sub_nonneg.mpr h1) (add_nonneg (by positivity : 0 ≤ 3*y) h2)]

/-- Exact algebraic rectangular section: the chosen inverse frame realizes every target. -/
theorem rectangularSection {m l p r : Type*} [Fintype m] [Fintype l] [Fintype p] [Fintype r]
    [DecidableEq m] [DecidableEq p] {S : Type*} [Semiring S]
    (A : Matrix m l S) (B : Matrix l m S) (T : Matrix r p S) (D : Matrix p r S)
    (K : Matrix m p S) (hAB : A * B = 1) (hDT : D * T = 1) :
    A * (B * K * D) * T = K := by
  rw [← Matrix.mul_assoc A (B*K) D, ← Matrix.mul_assoc A B K,
      Matrix.mul_assoc, hAB, hDT, Matrix.one_mul, Matrix.mul_one]

/-- The probability exponent uses exactly two bad blocks at the seed, not one. -/
theorem completionTwoBlocks (n b : ℕ) : n * (b*b) = b^2*n := by ring

end Bgs.NativeCoherentHistoryReversibilityFrameFinite

#print axioms Bgs.NativeCoherentHistoryReversibilityFrameFinite.orderedFirstRankTelescope
#print axioms Bgs.NativeCoherentHistoryReversibilityFrameFinite.cartesianResidual
#print axioms Bgs.NativeCoherentHistoryReversibilityFrameFinite.heraldedMargin
#print axioms Bgs.NativeCoherentHistoryReversibilityFrameFinite.heraldedSquared
#print axioms Bgs.NativeCoherentHistoryReversibilityFrameFinite.rectangularSection
#print axioms Bgs.NativeCoherentHistoryReversibilityFrameFinite.completionTwoBlocks
