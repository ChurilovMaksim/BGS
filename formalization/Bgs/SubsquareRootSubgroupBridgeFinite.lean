import Std

/-! Narrow algebraic checks for the subsquare-root envelope/coset bridge.
The Fourier tail estimate, adaptive log proof and native phase design are
analytic arguments in the reviewed sources. -/
namespace Bgs.SubsquareRootSubgroupBridgeFinite

/-- Integer first coordinate of the cat recurrence commutes with lifting
free subgroup coordinates by h. -/
theorem cosetRecFirst (a b x y h : Int) :
    3*(a+h*x)+4*(b+h*y)=(3*a+4*b)+h*(3*x+4*y) := by grind

/-- Second coordinate includes the prescribed low mark and free high mark. -/
theorem cosetRecSecond (a b x y h lo hi : Int) :
    2*(a+h*x)+3*(b+h*y)+lo+h*hi=(2*a+3*b+lo)+h*(2*x+3*y+hi) := by grind

/-- The arithmetic subgroup width and its alphabet multiply to N. -/
theorem liftDifference (h k n x y m : Int) (hn : h*k=n) (he : x-y=k*m) :
    h*x-h*y=n*m := by grind

/-- The adaptive radius being bounded in square by the geometric mean
has the stated denominator-cleared form. -/
theorem geometricBudget (M S K : Rat) (h : M*M≤S*K) : M*M-S*K≤0 := by grind

/-- A nonnegative count bound in each one-dimensional coset gives the
squared two-dimensional count bound, with denominators cleared. -/
theorem squareCountBudget (a b : Rat) (ha : 0≤a) (hb : 0≤b) (h : a≤b) :
    a*a≤b*b := by
  have t := Rat.mul_le_mul_of_nonneg_left h ha
  have u := Rat.mul_le_mul_of_nonneg_right h hb
  grind

end Bgs.SubsquareRootSubgroupBridgeFinite
#print axioms Bgs.SubsquareRootSubgroupBridgeFinite.cosetRecFirst
#print axioms Bgs.SubsquareRootSubgroupBridgeFinite.cosetRecSecond
#print axioms Bgs.SubsquareRootSubgroupBridgeFinite.liftDifference
#print axioms Bgs.SubsquareRootSubgroupBridgeFinite.geometricBudget
#print axioms Bgs.SubsquareRootSubgroupBridgeFinite.squareCountBudget
