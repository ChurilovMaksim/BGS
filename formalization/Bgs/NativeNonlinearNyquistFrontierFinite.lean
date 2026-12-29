import Lean

/-! Exact finite identities for the positive half-frame and the canonical cubic.
No universal spectral limit or analytic inverse cosine is formalized here. -/
namespace Bgs.NativeNonlinearNyquistFrontierFinite

private theorem sqnn (x : Rat) : 0 ≤ x*x := by
 by_cases h : 0 ≤ x
 · exact Rat.mul_nonneg h h
 · have hn : 0 ≤ -x := by grind
   have hp := Rat.mul_nonneg hn hn
   grind

theorem exactCubic (h : Rat) : h*(3-h)^2=9*h-6*h^2+h^3 := by grind

theorem cubicMajorant (h : Rat) : 4-h*(3-h)^2=(4-h)*(h-1)^2 := by grind

theorem tangentIntercept (h : Rat) :
   h*(3-h)^2-h*(9-12*h+3*h^2)=6*h^2-2*h^3 := by grind

theorem cubicFrontier (d : Rat) :
   16*((1/4:Rat)*(4*d)*(3-4*d)^2)=16*d*(3-4*d)^2 := by grind

theorem normalizedHalfMass (q A B : Rat) (h : A ≤ B) :
  q*(1-q)+A ≤ 1/4+(A+B)/2 := by
   have hsq := sqnn (q-1/2)
   grind

theorem perspectiveMixture (w d t : Rat) (h : w ≠ 0) :
 (w+t)*0+w*(d/w)=d := by grind

theorem belowOneEighth (d t z : Rat) (hd : d ≤ 1/8) (ht : 0 ≤ t)
 (hz : z*(1/4+t/2)=d) (hn : 0 ≤ z) : z ≤ 1/2 := by
 have hp := Rat.mul_nonneg hn ht
 grind

theorem increasingBranchDerivativeCost (h : Rat) (h0 : 0 ≤ h) (h1 : h ≤ 1/2) :
   0 ≤ 1-3*h^2+h^3 := by
 have hp := Rat.mul_nonneg h0 (show 0 ≤ 1/2-h by grind)
 have hq := Rat.mul_nonneg h0 (sqnn h)
 grind

end Bgs.NativeNonlinearNyquistFrontierFinite
