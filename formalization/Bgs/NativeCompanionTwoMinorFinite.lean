import Lean

/-! Exact finite index/algebra controls. Weyl alternant, companion interpolation
    and scalar comparison are proved in the analytic companion. -/
namespace Bgs.NativeCompanionTwoMinorFinite

theorem holeIndex (h r s d : Int) (hd : d=h-r-s) :
    r+d=h-s ∧ s+d=h-r := by grind

theorem convolutionIndex (p r s a b : Int) :
    (p-1-a-b)-(r-a)=p-r-1-b ∧
    (p-1-a-b)-(s-b)=p-s-1-a := by grind

theorem shiftedIndex (p s n : Int) :
    p+s+(n-s)=p+n ∧ n-(p+(n-s))=s-p := by grind

theorem minorCombination (a b c d : Rat) :
    (a-b)+(c-d)=a+c-b-d := by grind

theorem lowerCoeff (hPrev hNow : Rat) (h : hPrev=0) :
    hNow^2-hPrev^2=hNow^2 := by grind

theorem replicationScale (N L M : Rat) (h : N=L*M) :
    N^2=L^2*M^2 := by grind

end Bgs.NativeCompanionTwoMinorFinite
