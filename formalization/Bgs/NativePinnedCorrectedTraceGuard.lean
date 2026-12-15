import Lean

/-!
Finite algebraic checks for the conditioned trace bridge.
No anisotropic spaces, holomorphic trace, or dynamical estimate
is asserted in this file.
-/
namespace Bgs.NativePinnedCorrectedTraceGuard

variable {R : Type u} [Lean.Grind.Ring R]

/-- Difference after the uniformly invertible overlap matrix is removed. -/
theorem removeOverlap (A B B' U : R) (h : B*B' = 1) :
    A*B' - U = (A-U*B)*B' := by
  calc
    _ = A*B' - U*(B*B') := by rw [h]; grind
    _ = _ := by grind

/-- Similarity transports the ordered intervention as well as the evolution. -/
theorem orderedMark (S S' E F W : R) (h : S'*S = 1) :
    (S*E*S') * (S*W*S') * (S*F*S') = S*(E*W*F)*S' := by
  calc
    _ = S*E*(S'*S)*W*(S'*S)*F*S' := by
      simp [Lean.Grind.Semiring.mul_assoc]
    _ = _ := by rw [h]; grind

/-- In a total degree allocation the same central product factors;
the individual transverse allocations need not vanish. -/
theorem factorTwoControls (A B X Y Z : R) (h : X+Y+Z = 0) :
    A*B*X + A*B*Y + A*B*Z = 0 := by
  calc
    _ = A*B*(X+Y+Z) := by grind
    _ = 0 := by rw [h]; grind

/-- Positive Taylor insertions cannot exceed the available total degree. -/
theorem jetDegree (j l : Int) (hl : 1 ≤ l) :
    3*(j-l)+(l+2) ≤ 3*j ∧ j-l+1 ≤ j := by
  omega

end Bgs.NativePinnedCorrectedTraceGuard
