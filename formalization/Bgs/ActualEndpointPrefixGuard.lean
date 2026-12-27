import Std
/-! Six elementary proof kernels: the end-model arithmetic, a two-case
Orlicz convolution estimate, and charge counting.  This file does not
formalize Gibbs statistics, the all-dimensional prefix or quantum Egorov. -/
namespace Bgs.ActualEndpointPrefixGuard

/-- Two cases used after the positive-kernel Jensen bound. -/
theorem weighted_pair (x y lx ly : Nat)
    (mono : y ≤ x → ly ≤ lx) :
    x*y*ly ≤ x*x*lx + y*y*ly := by
  by_cases h : y ≤ x
  · have h1 : x*y ≤ x*x := Nat.mul_le_mul_left x h
    have h2 : x*y*ly ≤ x*x*lx := Nat.mul_le_mul h1 (mono h)
    omega
  · have h1 : x ≤ y := by omega
    have h2 : x*y*ly ≤ y*y*ly :=
      Nat.mul_le_mul_right ly (Nat.mul_le_mul_right y h1)
    omega

/-- Positivity of a weighted tail gives a finite counting bound, with no
eigenbasis or independence premise. Used only as the finite tail skeleton. -/
theorem weighted_count (c : Nat) (xs : List Nat) :
    c * (xs.filter (fun x => c ≤ x)).length ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a t ih =>
    by_cases h : c ≤ a
    · simp [h, Nat.mul_add]; omega
    · simp [h]; omega

/-- Level 24 and 25 intrinsic displacements after rational denominator clearing. -/
theorem finite_transport_24 : 117 * (41^24)^2 * 1000000 < (3033*100*10^80 : Nat) := by decide
theorem finite_transport_25 : 117 * (41^25)^2 * 1000 < (5098*100*10^80 : Nat) := by decide
/-- Uniform interval used on the bare tower and the derivative constant. -/
theorem square_bounds :
    3506^2 * 41 < (504*1000^2 : Nat) ∧
    14*1000^2 < (3742^2 : Nat) ∧
    6*100^2 < (245^2 : Nat) := by decide
/-- Exact integer checks after conservative square-root comparison.
All three intervals are strictly positive. -/
theorem literal_prefix_inequalities :
    122*10^16 < (10*(3506*10^5-245*3033)^2 : Nat) ∧
    10*(3742*10^5+245*3033)^2 < (141*10^16 : Nat) ∧
    (3742*100+245*5098)^2 < (264*10^10 : Nat) := by decide
end Bgs.ActualEndpointPrefixGuard

#print axioms Bgs.ActualEndpointPrefixGuard.weighted_pair
#print axioms Bgs.ActualEndpointPrefixGuard.weighted_count
#print axioms Bgs.ActualEndpointPrefixGuard.finite_transport_24
#print axioms Bgs.ActualEndpointPrefixGuard.finite_transport_25
#print axioms Bgs.ActualEndpointPrefixGuard.square_bounds
#print axioms Bgs.ActualEndpointPrefixGuard.literal_prefix_inequalities
