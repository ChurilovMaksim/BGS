import Lean

/-! Finite algebraic kernels for the two-interior-radius determinant-ratio
criterion. Analytic convolution, ergodicity and weak point laws are not
formalized here. -/
namespace Bgs.NativePositiveInteriorRatioFinite

/-- Positive ratio numerator/denominator difference. -/
theorem circleRatioDifference (r R c : Rat) :
    (1+R*R*r*r-2*R*r*c)-(R*R+r*r-2*R*r*c)
      =(1-R*R)*(1-r*r) := by grind

/-- Bound the numerator by the denominator using positive inner radii. -/
theorem circleRatioOrder (r R c : Rat)
    (hr : 0≤1-r*r) (hR : 0≤1-R*R) :
    R*R+r*r-2*R*r*c≤1+R*R*r*r-2*R*r*c := by
  have hm := Rat.mul_nonneg hR hr
  have hd := circleRatioDifference r R c
  grind

/-- The gap between the squared positive kernels. -/
theorem denominatorDifference (a b x : Rat) :
    ((b+a)*(b+a)+x)-((b-a)*(b-a)+x)=4*a*b := by grind

/-- Adjacent difference blocks telescope without an absolute convergence premise. -/
theorem differenceLink (x y z : Rat) : (y-x)+(z-y)=z-x := by grind

def telescope (f : Nat→Rat) : Nat→Rat
  | 0 => 0
  | n+1 => telescope f n+(f (n+1)-f n)

theorem telescopeExact (f : Nat→Rat) (n : Nat) :
    telescope f n=f n-f 0 := by
  induction n with
  | zero => simp [telescope] <;> grind
  | succ n ih =>
    simp [telescope, ih]
    grind

/-- Exclusion of an extra atom is measured by subtracting the exact constant mass. -/
theorem atomDifference (x c z : Rat) (h : x=c+z) : x-c=z := by grind

#print axioms circleRatioDifference
#print axioms circleRatioOrder
#print axioms denominatorDifference
#print axioms differenceLink
#print axioms telescopeExact
#print axioms atomDifference
end Bgs.NativePositiveInteriorRatioFinite
