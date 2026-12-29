import Lean

/-! Finite probability and marked-graph arithmetic only; the FUP, Gibbs input,
physical root amplitude and asymptotic statements are outside this module. -/
namespace Bgs.NativeSparseItineraryDistinctFinite

theorem overlapCap (a b e : Rat) (ha : e ≤ a) (hb : e ≤ b) (hs : a+b ≤ 1) : a ≤ 1-e ∧ b ≤ 1-e := by grind

theorem mismatchTilt (p e : Rat) (h : e ≤ p) : 1-p/2 ≤ 1-e/2 := by grind

theorem boundedCell (x y m : Rat) (hy : 0 ≤ y) (hm : x ≤ m) : x*y ≤ m*y := by
  exact Rat.mul_le_mul_of_nonneg_right hm hy

theorem twoWordSum (a b c d : Rat) : (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind

theorem sparseColumn (a b m d : Rat) (hd : a+b ≤ d) (hm : 0 ≤ m) : m*a+m*b ≤ m*d := by
  have h := Rat.mul_le_mul_of_nonneg_left hd hm
  grind

theorem distinctSubtraction (all diag rest : Rat) (h : all=diag+rest) : rest=all-diag := by grind

theorem remainderBound (m a b : Rat)  : m*a+m*b=m*(a+b) := by grind

end Bgs.NativeSparseItineraryDistinctFinite
