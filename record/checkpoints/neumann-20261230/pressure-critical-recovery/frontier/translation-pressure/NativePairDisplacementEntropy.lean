import Lean

/-! Finite rational algebra of the exact native pulse diagonal, cyclic symmetrization,
    entropy bookkeeping and sparse-library separation. No formalization of Anosov theory. -/
namespace Bgs.PairDisplacement

/-- One step of the Pearson identity after the positive denominators are cleared. -/
theorem pearson_cell (a r : Rat) : a^2 - r^2 = (a-r)^2+2*r*(a-r) := by grind

/-- Weighted Cauchy: the elementary two-cell residual is an exact square. -/
theorem two_cell_cauchy (a b r s : Rat) :
   (r+s)*(s*a^2+r*b^2)-r*s*(a+b)^2=(s*a-r*b)^2 := by grind

/-- The perspective a²/r is jointly convex, after clearing denominators in two cells. -/
theorem quadratic_perspective (a b r s : Rat) :
    0 ≤ (r+s)*(s*a^2+r*b^2)-r*s*(a+b)^2 := by
  rw [two_cell_cauchy]
  exact Lean.Grind.OrderedRing.sq_nonneg

/-- Finite many terms, with a real column's reciprocal supplied in the data. -/
def sumCells (f : Rat × Rat × Rat → Rat) : List (Rat × Rat × Rat) → Rat
  | [] => 0
  | a::xs => f a + sumCells f xs

theorem finite_pearson (xs : List (Rat × Rat × Rat))
    (hr : ∀ a ∈ xs, a.2.1 * a.2.2 = 1) :
    sumCells (fun a => a.1^2 * a.2.2) xs =
    sumCells (fun a => (a.1-a.2.1)^2 * a.2.2) xs
     + 2*sumCells (fun a => a.1) xs - sumCells (fun a => a.2.1) xs := by
  induction xs with
  | nil => simp [sumCells] <;> grind
  | cons x xs ih =>
    have hx : x.2.1*x.2.2=1 := hr x (by simp)
    have ht : ∀ a ∈ xs, a.2.1 * a.2.2=1 := by
      intro a ha
      exact hr a (by simp [ha])
    have hh := ih ht
    simp only [sumCells]
    grind

/-- Finite many terms: the inverse-column optimizer's affine cross terms sum to zero. -/
theorem minimum_residual (xs : List (Rat × Rat × Rat)) (c : Rat)
    (h : ∀ x ∈ xs, x.2.1*x.2.2 = c) :
    sumCells (fun x => x.2.1*x.1^2) xs =
    sumCells (fun x => x.2.1*(x.1-x.2.2)^2) xs
    + 2*c*sumCells (fun x => x.1) xs - c*sumCells (fun x=>x.2.2) xs := by
  induction xs with
  | nil => simp [sumCells] <;> grind
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht : ∀ a ∈ xs, a.2.1 * a.2.2=c := by
      intro a ha
      exact h a (by simp [ha])
    have hh := ih ht
    simp only [sumCells]
    grind

/-- Cyclic information bookkeeping h(Y|Z) and product entropy do not require Z Gibbs. -/
theorem convolution_information (a b t j c i : Rat)
    (h₁ : j=a+b) (h₂ : j=t+c) (h₃ : i=a-c) : i=t-b := by grind

/-- Strict entropy separation follows from the reference being excluded at the equality case. -/
theorem equilibrium_gap {a e ac p : Rat}
    (h₁ : a≤e) (h₂ : e-ac≤p) (he : a=e → e-ac<p) : a-ac<p := by
  grind

/-- Actual positive W6 root pair Fourier coefficient: real and imaginary roots are both retained. -/
theorem positive_pair_harmonic (x y : Rat) : 0 ≤ x*x+y*y := by
  have hx : 0≤x^2 := Lean.Grind.OrderedRing.sq_nonneg
  have hy : 0≤y^2 := Lean.Grind.OrderedRing.sq_nonneg
  grind

/-- Separating two subprobabilities by an event gives the two affinity-block budgets. -/
theorem separating_blocks (a b c d : Rat)
    (h₃ : a^2≤c) (h₄ : b^2≤d) : (a+b)^2≤2*(c+d) := by
  have hs : 0≤(a-b)^2 := Lean.Grind.OrderedRing.sq_nonneg
  grind

end Bgs.PairDisplacement
