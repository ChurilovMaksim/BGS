import Std

/-! Finite algebraic guards, not formal proofs of the spectral or stochastic limits. -/
namespace Bgs.HeatedDiffractionConeFinite

/-- The factor 2 and minus sign in the stationary forward/backward formula. -/
theorem forward_backward_cancellation (x₀ xᵤ d : Int) :
  (xᵤ-x₀-d) - (x₀-xᵤ-d) = 2*(xᵤ-x₀) := by omega

/-- Discrete telescoping still works for signed, nonmonotone paths. -/
theorem reverse_increment (a b c d₁ d₂ : Int) :
  (c-a-(d₁+d₂))-(c-b-d₂)=b-a-d₁ := by omega

/-- Distinct positive spectral centers stay disjoint from DC and their negatives. -/
theorem puncture_mirror (a b : Int) (ha : 0 < a) (hb : 0 < b) :
  a ≠ 0 ∧ a ≠ -b := by omega

/-- A positive-stage approximation must not fold the compensating zero mass into an interior bin. -/
theorem guarded_frequency_bins (a b e : Int) (h : a+2*e<b) : a+e < b-e := by omega

/-- Subcritical exponent for p=2; equality is intentionally not promoted. -/
theorem critical_threshold_guard (u v : Int) (h : u<3*v) : u+v<4*v := by omega

/-- Bounds for a finite stack of nonnegative costs imply the bound for any component. -/
theorem component_le_total (xs : List Nat) (x : Nat) (hx : x∈xs) : x ≤ xs.sum := by
  induction xs with
  | nil => simp at hx
  | cons y ys ih =>
    simp only [List.mem_cons] at hx
    simp only [List.sum_cons]
    rcases hx with h | h
    · omega
    · have h' := ih h; omega

/-- A compact-time error bound applies to each of two selected terminal indices, not to the random path supremum. -/
theorem selected_time_bound (a b c : Nat) (h₁ : a≤c) (h₂ : b≤c) : a+b≤2*c := by omega

end Bgs.HeatedDiffractionConeFinite
