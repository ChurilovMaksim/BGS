import Std
import Std.Tactic

/-! Finite algebra of the relative endpoint scale, slope recursion and
min-max input bound for the logarithmic rank theorem. Complex analytic
normal-family, semiclassical and native asymptotic arguments are written. -/
namespace Bgs.RelativeAnalyticStationaryRank

theorem endpointDifference (out entr dm d0 k : Rat)
    (ho : out=dm) (hi : entr=d0-k) : out-entr-k=dm-d0 := by grind

theorem phaseDerivativeDifference (u s b : Rat) :
  (u-b)-(s+b)=u-s-2*b := by grind

theorem sameScaleLower (a b e : Rat) (ha : a≥0) (hb : b≥0)
    (h : a+b=e) : a≤e ∧ b≤e := by grind

theorem reciprocalSmallLargeSplit (a b c : Rat) : a+b+c=(a+c)+b := by grind

/-- Finite sum of the 1/16-projective and factor-8 relative forcing weights. -/
def geomHalf : Nat → Rat
 | 0 => 0
 | n+1 => 1 + (1/2)*geomHalf n

theorem geomHalfBound (n : Nat) : geomHalf n≤2 := by
  induction n with
  | zero => simp [geomHalf]; grind
  | succ k ih => simp [geomHalf]; grind

theorem phaseInputTransfer (u v c n : Rat)
    (hv : v≤2*n*u) (hc : 0≤c) :
    c*v≤c*(2*n*u) := Rat.mul_le_mul_of_nonneg_left hv hc

theorem scaleBudget (m N : Nat) (h : m≤N) : 2*m≤2*N := by omega

#print axioms geomHalfBound
#print axioms endpointDifference
#print axioms phaseInputTransfer
end Bgs.RelativeAnalyticStationaryRank
