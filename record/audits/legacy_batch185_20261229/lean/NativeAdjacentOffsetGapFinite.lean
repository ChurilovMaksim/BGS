import Std

/-! Scoped algebraic checks for the fixed-alphabet adjacent-offset mechanism.
No analytic Weyl calculus, moment convergence or uniform spectral gap is
axiomatized here. This checks only full-power conjugation and loss algebra. -/
namespace Bgs.NativeAdjacentOffsetGapFinite

variable {G : Type}
variable (mul : G → G → G) (one : G)
def power (mul : G → G → G) (one a : G) : Nat → G
  | 0 => one
  | n+1 => mul (power mul one a n) a

theorem conjugatePower
    (assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c))
    (units : ∀ a, mul a one=a ∧ mul one a=a)
    (z zi e : G) (leftInv : mul zi z=one) (rightInv : mul z zi=one) :
    ∀ m : Nat, power mul one (mul (mul zi e) z) m =
                     mul (mul zi (power mul one e m)) z := by
  intro m
  induction m with
  | zero =>
    simp only [power, (units zi).1, leftInv]
  | succ m ih =>
    simp only [power]
    rw [ih]
    calc
      mul (mul (mul zi (power mul one e m)) z) (mul (mul zi e) z)
          = mul (mul zi (power mul one e m)) (mul z (mul (mul zi e) z)) := assoc _ _ _
      _ = mul (mul zi (power mul one e m)) (mul (mul z (mul zi e)) z) := by
          rw [assoc z (mul zi e) z]
      _ = mul (mul zi (power mul one e m)) (mul e z) := by
          rw [← assoc z zi e, rightInv, (units e).2]
      _ = mul (mul zi (mul (power mul one e m) e)) z := by
          rw [← assoc (mul zi (power mul one e m)) e z, assoc zi (power mul one e m) e]

/-- Difference-word phase cancellation, independent of all affine residues. -/
theorem affineCancel (a b c t u : Int) :
  a*u+b*t-c*t-a*u+c*t-b*t=0 := by grind

/-- A primitive-phase defect forces the added monitor's squared distance budget
to cost at most twice the old single-monitor squared loss plus twice that defect. -/
theorem adjacentSquared (x y : Int) : (x+y)^2 ≤ 2*x*x+2*y*y := by
  have H := Int.sq_nonneg (x-y)
  grind

/-- Clearing denominators, the augmented average loss is dominated by
the original three measured squared distances and the primitive defect. -/
theorem lossBudget (a b c d : Int) :
    a*a+b*b+c*c+(b+d)^2 ≤ 3*(a*a+b*b+c*c)+2*d*d := by
  have hh := adjacentSquared b d
  have h₁ := Int.sq_nonneg a
  have h₂ := Int.sq_nonneg c
  grind

end Bgs.NativeAdjacentOffsetGapFinite
#print axioms Bgs.NativeAdjacentOffsetGapFinite.conjugatePower
#print axioms Bgs.NativeAdjacentOffsetGapFinite.affineCancel
#print axioms Bgs.NativeAdjacentOffsetGapFinite.lossBudget
