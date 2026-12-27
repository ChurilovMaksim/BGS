import Mathlib
/-! Scalar algebra guards for exact bridge arithmetic and compact clock comparison.
These do not formalize the Markov geometry, analytic cutoff, or primitive shadowing estimates. -/
namespace Bgs.NativeBridgeAndClockFinite
theorem gauge_increment_recovery {G : Type*} [AddCommGroup G] (a b : G) :
    b - (b - a) = a := by abel
theorem gauge_endpoint_telescope {G : Type*} [AddCommGroup G] (a b c d : G) :
    (b-a)+(c-b)+(d-c)=d-a := by abel
theorem cutoffs_partition (x y : ℝ) (h : x*y=x) :
    1-(1-x)*y=x+(1-y) := by linarith
theorem gram_projection (n : ℝ) (hn : n > 1) :
    (1/n)^2 / (1-(1/n)^2)=1/(n^2-1) := by
  have hn0 : n ≠ 0 := by linarith
  have hn1 : n^2-1 ≠ 0 := by nlinarith
  have hdiv : 1 - (1/n)^2 ≠ 0 := by
    intro he
    field_simp [hn0] at he
    nlinarith
  field_simp [hn0,hn1,hdiv]
theorem balanced_mask (a b c d : ℝ) (h : a+b=c+d) :
    a+b-c-d=0 := by linarith
theorem residual_split (a b c : ℝ) : |a-c| ≤ |a-b|+|b-c| := by
  calc
    |a-c| = |(a-b)+(b-c)| := by congr 1 <;> ring
    _ ≤ _ := abs_add_le _ _
#print axioms gauge_increment_recovery
#print axioms gauge_endpoint_telescope
#print axioms cutoffs_partition
#print axioms gram_projection
#print axioms balanced_mask
#print axioms residual_split
end Bgs.NativeBridgeAndClockFinite
