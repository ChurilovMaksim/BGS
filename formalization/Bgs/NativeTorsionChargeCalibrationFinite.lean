import Lean
/-! Bounded finite integer/rational kernels for the homoclinic character
separation, torsion echo and selected canonical compensation. The actual
weighted Wiener graph, limiting pressure, and spectral conclusions are NOT
formalized in this file. -/
namespace Bgs.NativeTorsionChargeCalibrationFinite

theorem centralPhaseIncrementBound (a b c D : Int)
    (ha₁ : -D < 8*a) (ha₂ : 8*a < D)
    (hb₁ : -D < 8*b) (hb₂ : 8*b < D)
    (hc₁ : -D < 8*c) (hc₂ : 8*c < D) :
    -D < b-6*a+c ∧ b-6*a+c < D := by omega

theorem noNonzeroIntegerMultiple (v D q : Int) (hD : 0 < D)
    (hv₁ : -D < v) (hv₂ : v < D) (hv : v = D*q) : q = 0 := by
  by_cases h : q = 0
  · exact h
  have hs : q ≥ 1 ∨ q ≤ -1 := by omega
  cases hs with
  | inl hp =>
    have hx : D*1 ≤ D*q := Int.mul_le_mul_of_nonneg_left hp (by omega)
    omega
  | inr hm =>
    have hx : D*q ≤ D*(-1) := Int.mul_le_mul_of_nonneg_left hm (by omega)
    omega

theorem catCayleyHamiltonEntry (a b : Int) :
    3*(3*a-4*b)-4*(-2*a+3*b) - 6*(3*a-4*b)+a = 0 := by omega

theorem catCayleyHamiltonEntrySecond (a b : Int) :
    -2*(3*a-4*b)+3*(-2*a+3*b) - 6*(-2*a+3*b)+b = 0 := by omega

theorem levelLiftDetUnit : (82:Int)*82-58*116 = -4 := by decide

theorem cyclicPhysicalLength (l d g k p : Nat) (hl : l=g*k) (hd : d=g*p) :
    d*k=l*p := by rw [hl,hd]; ac_rfl

theorem echoTelescoping (p x : Rat) : (p-1)*x+x=p*x := by grind

theorem positiveEchoZeroAlgebra (p t : Rat) :
    (4-p+t) + p*t = (4-p)+(p+1)*t := by grind

theorem exactGeometricZeroFraction :
    (4:Rat)/5 + (40:Rat)/25*((42:Rat)/(41^2-1)+(4-(41:Rat))/(41^3-1))
      = (36146:Rat)/43075 := by grind

theorem exactSelectedZeroFraction :
    (4:Rat)/5 + (40:Rat)/(5*(41^3-1)) = (6893:Rat)/8615 := by grind

theorem canonicalSplitSum : (144584:Rat)/43075 + (27716:Rat)/43075 = 4 := by grind

theorem signedSelectedSplitSum (c : Rat) :
    -(4:Rat)/3*c - (4:Rat)/3*(1-c) = -(4:Rat)/3 := by grind

#print axioms centralPhaseIncrementBound
#print axioms noNonzeroIntegerMultiple
#print axioms catCayleyHamiltonEntry
#print axioms catCayleyHamiltonEntrySecond
#print axioms levelLiftDetUnit
#print axioms cyclicPhysicalLength
#print axioms echoTelescoping
#print axioms positiveEchoZeroAlgebra
#print axioms exactGeometricZeroFraction
#print axioms exactSelectedZeroFraction
#print axioms canonicalSplitSum
#print axioms signedSelectedSplitSum
end Bgs.NativeTorsionChargeCalibrationFinite
