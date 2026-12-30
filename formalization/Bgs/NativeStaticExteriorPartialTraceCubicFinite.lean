import Lean

/-! Finite algebraic scalar kernels underlying the geometric expansion,
positive error composition, and symmetric square-root norm comparison.
The actual tensor Feshbach transfer and Schatten estimates are analytic. -/
namespace Bgs.NativeStaticExteriorPartialTraceCubicFinite

/-- The factor 1-r²/h² identity, avoiding division. -/
theorem radialFactor (r h : Rat) (hh : h=1-r) : 1-r^2=h*(1+r) := by grind

/-- Resolvent geometric identity tested after clearing its divisor. -/
theorem resolventFactor (r h u q : Rat) (hh : h=1-r) (hu : u*(1-r*q)=1) :
    r*u*(q-1)=h*u-1 := by grind

/-- Exterior compression's scalar positive squared triangle. -/
theorem projectionSquare (a b : Rat) : (a-b)^2≤2*a^2+2*b^2 := by
  have h : 0≤(a+b)^2 := by
    by_cases hab : 0≤a+b
    · have hhh := Rat.mul_nonneg hab hab
      grind
    · have hab' : 0≤-(a+b) := by grind
      have hhh := Rat.mul_nonneg hab' hab'
      grind
  grind

/-- Three-error positive norm triangle. -/
theorem threeErrors (a b c : Rat) (h1 : 0≤(a-b)^2) (h2 : 0≤(a-c)^2) (h3 : 0≤(b-c)^2) :
    (a+b+c)^2≤3*(a^2+b^2+c^2) := by grind

/-- CP cross contribution plus positive error combines to a full square. -/
theorem cpTriangle (a b e : Rat) (ha : a≤b^2+e^2+2*b*e) :
    a≤(b+e)^2 := by grind

/-- Normalized trace factor for a double partial trace. -/
theorem normalization (n a b : Rat) (h : n*a=b) :
    n*n*a=n*b := by grind

/-- Symmetric root difference from the two scalar triangle bounds. -/
theorem symmetricRoot (a b e : Rat) (ha : a≤b+e) (hb : b≤a+e) :
    a-b≤e ∧ b-a≤e := by grind

/-- Positive operator trace bound enters quadratically after normalization. -/
theorem energyError (op tr j : Rat) (h1 : 0≤op) (h2 : tr≤j) :
    op*tr≤op*j := Rat.mul_le_mul_of_nonneg_left h2 h1

#print axioms radialFactor
#print axioms resolventFactor
#print axioms projectionSquare
#print axioms threeErrors
#print axioms cpTriangle
#print axioms normalization
#print axioms symmetricRoot
#print axioms energyError
end Bgs.NativeStaticExteriorPartialTraceCubicFinite
