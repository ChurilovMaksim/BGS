import Lean

namespace NativeGradedFredholmDeterminantsPairedAutomataFinite

theorem signsPair (a b : Int) :
    (1-a)*(1-b)=1-a-b+a*b := by
  simp only [Int.sub_mul, Int.mul_sub, Int.one_mul, Int.mul_one]
  omega

theorem closedTwoStateTrace (a b c d : Int) :
    (a*a+b*c)+(c*b+d*d)=a*a+d*d+2*b*c := by
  rw [Int.mul_comm c b]
  simp only [Int.mul_assoc]
  omega

theorem gradedSectorMarginCleared : (25 : Nat)*1001 < 26*1000 := by decide

end NativeGradedFredholmDeterminantsPairedAutomataFinite
