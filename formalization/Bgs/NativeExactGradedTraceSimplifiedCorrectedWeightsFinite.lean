import Lean

namespace NativeExactGradedTraceSimplifiedCorrectedWeightsFinite

theorem verticalDetTwoByTwo (a b c d : Int) :
    1-(a+d)+(a*d-b*c) = (1-a)*(1-d)-b*c := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
  omega

theorem gradedHorizontal (a b c d q : Int) :
    (1-(a+d)+(a*d-b*c)) - q*(1-(a+d)+(a*d-b*c))
      = (1-q)*((1-a)*(1-d)-b*c) := by
  rw [verticalDetTwoByTwo]
  simp only [Int.sub_mul, Int.one_mul]

theorem nontrivialSectorMarginCleared :
    (172 : Nat)*10+1 < 18*100 := by decide

end NativeExactGradedTraceSimplifiedCorrectedWeightsFinite
