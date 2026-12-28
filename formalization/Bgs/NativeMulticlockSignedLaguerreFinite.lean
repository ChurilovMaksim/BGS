import Lean

/-! Scoped finite two-clock multiplicity, square completion and cubic
majorization. No analytic Cauchy, physical Gram limit or BGS is formalized. -/
namespace Bgs.NativeMulticlockSignedLaguerreFinite

theorem sharedMin (a b c d : Nat) :
    min a b+min c d≤min (a+c) (b+d) := by omega

theorem crossRemainder (a b c d : Nat) :
    min (a+c) (b+d)
      = min a b+min c d+(min (a+c) (b+d)-(min a b+min c d)) := by omega

theorem squareCompletion (a b c d : Rat) :
    a*a+b*b/2-(a*a-2*a*a*c*c+2*a*b*c*d)
      =2*(a*c-b*d/2)^2+b*b*(1-d*d)/2 := by grind

theorem nonnegativeGap (lhs rhs p q : Rat) (h : rhs-lhs=p+q)
    (hp : 0≤p) (hq : 0≤q) : lhs≤rhs := by grind

theorem mixedMarker (t s a b c d : Rat) :
    t*a*b+s*a*d+s*c*b+t*c*d-(a+c)*(b+d)
      = (t-1)*(a*b+c*d)+(s-1)*(a*d+c*b) := by grind

theorem cubeControlled (v M : Rat) (hv : 0≤v) (h : v≤M) :
    v*v*v≤M*(v*v) := by
  have hh : 0≤v*v := Rat.mul_nonneg hv hv
  have hh2 := Rat.mul_le_mul_of_nonneg_right h hh
  simpa [Rat.mul_assoc] using hh2

theorem exponentialBudget (a b c D : Rat) (h1 : a≤D) (h2 : b≤D)
    (h3 : c = a+b) : c ≤ 2*D := by grind

theorem twoShoreMass (a b c d : Rat) :
    (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind

end Bgs.NativeMulticlockSignedLaguerreFinite
