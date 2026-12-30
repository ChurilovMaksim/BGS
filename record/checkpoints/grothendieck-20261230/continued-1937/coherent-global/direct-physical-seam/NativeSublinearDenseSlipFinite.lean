import Mathlib

open Finset

theorem exact_linear_reference_correction {G : Type*} [AddCommGroup G]
    (A : G →+ G) (z d n b : G)
    (hz : A z-z-n=b) (hd : A d-d=b) :
    A (z-d)-(z-d)=n := by
  calc
    A (z-d)-(z-d) = (A z-z-n)-(A d-d)+n := by rw [map_sub]; abel
    _ = n := by rw [hz,hd]; simp

theorem greedy_window_lower (H L q : ℝ) (hL : 0<L) (h : H≤(2*L)*q) :
    H/(2*L)≤q := by
  apply (div_le_iff₀ (by positivity : 0<2*L)).2
  simpa [mul_comm] using h

theorem constrained_weight_product {ι : Type*} (s : Finset ι) (f g : ι → ℝ)
    (h : ∀ i∈s, g i≤f i) :
    Real.exp (-(∑ i ∈ s, f i)) ≤ Real.exp (-(∑ i ∈ s, g i)) := by
  exact Real.exp_le_exp.mpr (neg_le_neg (sum_le_sum h))

theorem entropy_margin (χ L R h v : ℝ) (_hχ : 0≤χ) (_hL : 0≤L)
    (hcost : R*h+v≤χ*L/2) : -χ*L+R*h+v≤ -χ*L/2 := by linarith

#print axioms exact_linear_reference_correction
#print axioms greedy_window_lower
#print axioms constrained_weight_product
#print axioms entropy_margin
