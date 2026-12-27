import Std
/-! Finite scalar constants for separated four-atom linear inverse. The
operator-valued contraction and atom matching are mathematical proof steps. -/
namespace Bgs.NativeSeparatedOneStepLinear
set_option maxHeartbeats 0

theorem separation_margin (a d : Rat) (h : d ≤ a/4) :
  3*a/4 ≤ a-d := by grind

theorem six_pair_small_ball : (1/36 : Rat)/(1/3)=1/12 ∧ 6*(1/12 : Rat)<1 := by grind

theorem lagrange_total_guard : (96 : Rat)*147*(4/3)^3+32 <35000 := by grind

end Bgs.NativeSeparatedOneStepLinear
#print axioms Bgs.NativeSeparatedOneStepLinear.separation_margin
#print axioms Bgs.NativeSeparatedOneStepLinear.six_pair_small_ball
#print axioms Bgs.NativeSeparatedOneStepLinear.lagrange_total_guard
