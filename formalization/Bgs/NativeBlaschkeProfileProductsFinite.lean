import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic

/-! Finite algebraic kernels for exact ordinary reference profile and finite
products of shifted Blaschke functions. No reference scaling limit is formalized. -/
namespace Bgs.BlaschkeProfileProducts
open scoped BigOperators

 theorem geometricTwice (t : ℝ) (n : ℕ) :
    (t^2-1)*(∑ j ∈ Finset.range n,t^(2*j)) = t^(2*n)-1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ,mul_add,ih, Nat.mul_succ, pow_add]
    ring

 theorem hookGeometric (t : ℝ) (ht : 0 < t) (n : ℕ) :
    (1-t)^2*(∑ j ∈ Finset.range n,t^(2*j)) = ((t-1)/(t+1))*(t^(2*n)-1) := by
  have h := geometricTwice t n
  rw [← h]
  have hne : t+1 ≠ 0 := by positivity
  field_simp [hne]
  ring

 theorem tailJunction (z : ℝ) : 1-(1+z^2)/2=(1-z^2)/2 := by ring

 theorem meanSquareBudget (n b v : ℝ) : (b*n)^2+2*v-(b*n)^2 = 2*v := by ring

 theorem finiteBandPrefixBound (p t N : ℝ) (hp : 0 ≤ p) (hN : 0 < N) :
    |p*t/N| = p*|t|/N := by rw [abs_div,abs_mul,abs_of_nonneg hp,abs_of_pos hN]

 theorem integerWindingMean (N b : ℕ) (hN : 0 < N) : ((b*N:ℕ):ℝ)/(N:ℝ) = b := by
  push_cast
  field_simp

end Bgs.BlaschkeProfileProducts

#print axioms Bgs.BlaschkeProfileProducts.geometricTwice
#print axioms Bgs.BlaschkeProfileProducts.hookGeometric
#print axioms Bgs.BlaschkeProfileProducts.tailJunction
#print axioms Bgs.BlaschkeProfileProducts.meanSquareBudget
#print axioms Bgs.BlaschkeProfileProducts.finiteBandPrefixBound
#print axioms Bgs.BlaschkeProfileProducts.integerWindingMean
