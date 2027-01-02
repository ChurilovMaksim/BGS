import Std

/-! Independent finite recovery kernels. No proof of Anosov shadowing, transfer,
   a thermodynamic limit, or of native spectral universality is asserted. -/
namespace Bgs.DiracHandoff

def countAt (N degree : Int) : Int :=
  (if degree ≤ N then 1 else 0) + (if degree < N then 1 else 0)

def loss (N degree step : Int) : Int := countAt N degree - countAt N (degree+step)

theorem exact_boundary (N : Int) : countAt N N = 1 := by simp [countAt]
theorem below_boundary (N x : Int) (h : x < N) : countAt N x = 2 := by
  have h' : x ≤ N := by omega
  simp [countAt,h,h']
theorem above_boundary (N x : Int) (h : N < x) : countAt N x = 0 := by
  have h₁ : ¬ x ≤ N := by omega
  have h₂ : ¬ x < N := by omega
  simp [countAt,h₁,h₂]
theorem one_shift (N x : Int) :
  loss N x 1 = if x = N ∨ x + 1 = N then 1 else 0 := by
  unfold loss countAt
  grind

theorem telescope (N x s t : Int) : loss N x (s+t) = loss N x s + loss N (x+s) t := by
  simp only [loss, Int.add_assoc]; omega

theorem adjacent_unique (N j k : Int)
  (hj : 2*j = N ∨ 2*j+1 = N) (hk : 2*k = N ∨ 2*k+1 = N) : j = k := by omega

theorem adjacent_existence (N : Int) : ∃ j : Int, 2*j = N ∨ 2*j + 1 = N := by
  exact ⟨N/2, by omega⟩

theorem alternating_additive_corners (h a b : Int) :
  h-(h-a)-(h-b)+(h-a-b) = 0 := by omega

theorem rational_two_swap (a b c d : Rat) :
  a*c - b*c - a*d + b*d = (a-b)*(c-d) := by grind

theorem rational_reflection (N a b : Int) (h : a+b=N-1) :
  (N-a)*(N-b)=a*b+N := by grind

end Bgs.DiracHandoff
#print axioms Bgs.DiracHandoff.exact_boundary
#print axioms Bgs.DiracHandoff.below_boundary
#print axioms Bgs.DiracHandoff.above_boundary
#print axioms Bgs.DiracHandoff.one_shift
#print axioms Bgs.DiracHandoff.telescope
#print axioms Bgs.DiracHandoff.adjacent_unique
#print axioms Bgs.DiracHandoff.adjacent_existence
#print axioms Bgs.DiracHandoff.alternating_additive_corners
#print axioms Bgs.DiracHandoff.rational_two_swap
#print axioms Bgs.DiracHandoff.rational_reflection
