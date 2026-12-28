import Lean

/-! Primitive-vector divisibility and integer-torsion reparametrization
arithmetic for the fixed weight-class scalar character gap companion.
No analytic Lie or quantum gap assertion is formalized here. -/
namespace Bgs.NativeFixedWeightOneAxisGapFinite

-- A given Bezout witness for primitive (x,y) forces a | A from
-- a | A*x and a | A*y. Stating witnesses explicitly avoids invoking
-- the number-theoretic existence result in this finite kernel.
theorem primitiveDivisibility (a A x y r s u v : Int)
    (hprim : r*x+s*y=1) (hx : A*x=a*u) (hy : A*y=a*v) :
    A=a*(r*u+s*v) := by
  grind

theorem primitiveProjectionConversely (a A x y h : Int) (ha : A=a*h) :
    A*x=a*(h*x) ∧ A*y=a*(h*y) := by
  grind

-- Opposite and equal signed classes at exactly the selected magnitude.
theorem sameMagnitudePositive (a x y p q : Int) (ha : a≠0)
    (hx : a*x=a*p) (hy : a*y=a*q) : x=p ∧ y=q := by
  exact ⟨Int.eq_of_mul_eq_mul_left ha hx,Int.eq_of_mul_eq_mul_left ha hy⟩
theorem sameMagnitudeNegative (a x y p q : Int) (ha : a≠0)
    (hx : a*x=(-a)*p) (hy : a*y=(-a)*q) : x= -p ∧ y= -q := by
  rw [Int.neg_mul, ← Int.mul_neg] at hx hy
  exact ⟨Int.eq_of_mul_eq_mul_left ha hx,Int.eq_of_mul_eq_mul_left ha hy⟩

-- Reducing the global integer torsion mark changes the weighted
-- numerator by a multiple of the modulus, regardless of gcd(a,N).
theorem weightedReduction (a N j r h : Int) (hmark : r=j-N*h) :
    a*r=a*j-N*(a*h) := by
  grind

end Bgs.NativeFixedWeightOneAxisGapFinite
