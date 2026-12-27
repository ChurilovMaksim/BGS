import Std

/-! Arithmetic constituent checks for the spectral rank and averaged
Schur loss theorem. No formalization of the full operator theorem. -/
namespace Bgs.NativeCollectiveTotalHopHighHighRankFinite

/-- N³ retained rows and columns, squared matrix entry N^-4, gives N². -/
theorem coordinateRankExponent : (3+3-4 : Nat)=2 := by decide

/-- Fourth-power loss margin cleared at the finite denominator 100. -/
theorem bernoulliFourthFinite :
  ∀ e : Fin 51, 100^4-(100-e.val)^4≤4*e.val*100^3 := by decide

/-- A fixed N² Frobenius budget and threshold at least one-half
pays at most four times the Frobenius budget in rank. -/
theorem rankThreshold : (2 : Nat)^2=4 := by decide

end Bgs.NativeCollectiveTotalHopHighHighRankFinite
