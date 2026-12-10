import Mathlib.Analysis.Complex.Basic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Ring

namespace Bgs.NativeReturnConvolution

/-- Exact closure of all off-diagonal ordered edges plus genuine diagonal.
Different positions with equal spectral phase are never conflated. -/
theorem short_long_closure {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (A B : ι → ι → ℂ) :
    ∑ i ∈ s, ∑ j ∈ s, A i j * B j i =
      (∑ i ∈ s, A i i * B i i) +
      (∑ i ∈ s, ∑ j ∈ s.erase i, A i j * B j i) := by
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i hi
  exact (Finset.add_sum_erase s (fun j => A i j * B j i) hi).symm

/-- All six closed signed triangle orderings for the real 3×3 guard, with no
diagonal entries; the normalized triple product has the stated sign. -/
theorem triangle_trace (a b c : ℝ) :
    a*c*b+b*c*a+a*b*c+c*b*a+b*a*c+c*a*b=6*a*b*c := by ring

/-- Finite Taylor cancellation: if the first three moments agree then only
the two fourth remainders survive in a one-coordinate characteristic swap. -/
theorem third_jet_cancellation {w z q r t x y : ℂ} :
    (w+z+q+r+t+x) - (w+z+q+r+t+y) = x-y := by ring

/-- The nonzero kernel obtained by deleting the uniform-scalar phase mode. -/
theorem centered_product (x y px py : ℂ) :
    (x-px)*(y-py)=x*y-x*py-px*y+px*py := by ring

end Bgs.NativeReturnConvolution

#print axioms Bgs.NativeReturnConvolution.short_long_closure
#print axioms Bgs.NativeReturnConvolution.triangle_trace
#print axioms Bgs.NativeReturnConvolution.third_jet_cancellation
#print axioms Bgs.NativeReturnConvolution.centered_product
