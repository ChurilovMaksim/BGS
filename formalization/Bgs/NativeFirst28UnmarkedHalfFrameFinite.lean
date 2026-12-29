import Lean

/-! Exact finite arithmetic of the split half-frame bounds; the analytic
Cayley estimate and the weak Sine limit are not formalized here. -/
namespace Bgs.NativeFirst28UnmarkedHalfFrameFinite

theorem tenHalf (k : Nat) : 10*k + 5 = 5*(2*k+1) := by omega

theorem shiftedFive (l : Nat) (h : 5 ≤ l) : (l-5)+5=l := by omega

theorem squareSplit (m : Rat) : (8*m+1)^2=64*m^2+16*m+1 := by grind

theorem shellCost : (9:Rat)*(1/4+4/256)<12/5 := by grind

theorem budget : (12/5:Rat)*(4*(22/7)*41/8000)^2+
 32*(15*10^9)*(55*3/(10^18))<11/1000 := by grind

theorem twoRoots : (105/1000:Rat)^2>11/1000 ∧
 (173/1000:Rat)^2>50/1681 ∧ (278/1000:Rat)^2<2/25 := by grind

theorem exactRepresentative :
 (41^28:Nat)^3 * 10^25 < 3*10^160 := by decide

end Bgs.NativeFirst28UnmarkedHalfFrameFinite
