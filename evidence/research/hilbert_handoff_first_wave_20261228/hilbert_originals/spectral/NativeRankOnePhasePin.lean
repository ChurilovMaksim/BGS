import Lean

/-! Exact rational scalar certificates and grid-floor kernels of the rank-one
Clark pin theorem. Random configurations, Fredholm, H², and analytic transport
are proved in the companion note, not asserted as formalized by this file. -/
namespace Bgs.NativeRankOnePhasePin

/-- An arc of mass d has discrepancy at least M/2, and K*d >= M. -/
theorem pinCube (M K d V : Rat) (hM : 0 ≤ M) (hK : 0 ≤ K)
    (hArc : M ≤ K*d) (hVar : M^2*d ≤ 4*V) : M^3 ≤ 4*K*V := by
  have ha := Rat.mul_le_mul_of_nonneg_left hArc (Rat.pow_nonneg (n := 2) hM)
  have hb := Rat.mul_le_mul_of_nonneg_left hVar hK
  grind

/-- Uniform target accuracy from a positive right-hand-side certificate. -/
theorem pinAccuracy (M K d V E ε : Rat) (hM : 0 ≤ M) (hε : 0 < ε)
    (hK : 0 ≤ K) (hArc : M ≤ K*d) (hVar : M^2*d ≤ 4*V)
    (hBound : V ≤ E) (hCheck : 4*K*E < ε^3) : M < ε := by
  have hc := pinCube M K d V hM hK hArc hVar
  have hz := Rat.mul_le_mul_of_nonneg_left hBound (show 0 ≤ 4*K by grind)
  by_cases h : M < ε
  · exact h
  have hp := Rat.mul_nonneg (show 0 ≤ M-ε by grind)
    (show 0 ≤ M^2 + M*ε + ε^2 by
      have := Rat.pow_nonneg (n:=2) hM
      have := Rat.mul_nonneg hM (Rat.le_of_lt hε)
      have := Rat.pow_nonneg (n:=2) (Rat.le_of_lt hε)
      grind)
  grind

theorem leftTent (t : Rat) (hl : 5/4 ≤ t) (hu : t ≤ 3/2) :
    t*(16*t-20) ≤ 6 := by
  have := Rat.mul_nonneg (show 0 ≤ 3/2-t by grind) (show 0 ≤ 16*t+4 by grind)
  grind

theorem rightTent (t : Rat) (hl : 3/2 ≤ t) : t*(28-16*t) ≤ 6 := by
  have := Rat.mul_nonneg (show 0 ≤ t-3/2 by grind) (show 0 ≤ 16*t-4 by grind)
  grind

/-- Rational floor count: F,s have common positive integer denominator q. -/
def count (F : Int → Int) (s u v q : Int) : Int := (F v-s)/q - (F u-s)/q

theorem sharedFloor (F : Int → Int) (s u v w q : Int) :
    count F s u v q + count F s v w q = count F s u w q := by
  unfold count
  omega

theorem floorNonneg (F : Int → Int) (s u v q : Int) (hq : 0 < q)
    (hF : F u ≤ F v) : 0 ≤ count F s u v q := by
  have h := Int.ediv_le_ediv hq (show F u-s ≤ F v-s by omega)
  unfold count
  omega

def clockMean (r : Rat) : Rat := 8*r^6+72*r^2*(1-r^2)^2

theorem fourCoeffs (r : Rat) :
    (4:Rat)*((r^3:Rat)^2+((3:Rat)*r*(1-r^2))^2+(((-3:Rat)*r)*(1-r^2))^2+(-(r^3:Rat):Rat)^2) = clockMean r := by
  unfold clockMean
  grind

theorem scalarBracket : clockMean (1/5)<8/3 ∧ 8/3<clockMean (1/4) := by
  unfold clockMean
  grind

#print axioms pinCube
#print axioms pinAccuracy
#print axioms leftTent
#print axioms rightTent
#print axioms sharedFloor
#print axioms floorNonneg
#print axioms fourCoeffs
#print axioms scalarBracket
end Bgs.NativeRankOnePhasePin
