import Lean

namespace NativeMovingItineraryHalfExpansionWeightedDefectsFinite

theorem singleDefectExpansion (a b c d : Int) :
    (a+b)*(c+d)=a*c+a*d+b*c+b*d := by
  simp only [Int.add_mul, Int.mul_add]
  omega

theorem convolutionTwoDefects (f₀ f₁ f₂ d : Int) :
    f₂+d*(f₀*(f₁+d*f₀*f₀)+f₁*f₀)
      = f₂+d*f₀*f₁+d*f₁*f₀+d*f₀*d*f₀*f₀ := by
  simp only [Int.mul_add, Int.mul_left_comm, Int.mul_comm]
  omega

theorem strictExponentMargin (sigma gamma : Nat) (hs : sigma < gamma) :
    0 < gamma - sigma := by omega

end NativeMovingItineraryHalfExpansionWeightedDefectsFinite
