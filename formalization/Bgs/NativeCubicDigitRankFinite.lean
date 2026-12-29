import Lean

/-! Finite algebra of the third-order digit differences and endpoint. The
infinite 41-adic Jacobi jet estimates are inherited analytic input, not
asserted to be formalized in this file. -/
namespace Bgs.NativeCubicDigitRankFinite

/-- The nonzero, endpoint-aware coefficient in the first join. -/
theorem firstEndpointSecondDifference :
  (12: Int)*(1^2-(1+1)^2)-12*(0-(0+1)^2) = -24 := by decide

/-- Exact second difference of a quadratic at three digits. -/
theorem secondDigit (a b c t : Int) :
 (a+b*(t+2)+c*(t+2)^2)-2*(a+b*(t+1)+c*(t+1)^2)+(a+b*t+c*t^2)=2*c := by grind

/-- Three genuine forward differences kill the lower coefficients. -/
theorem thirdDigit (a b c d t : Int) :
 (a+b*(t+3)+c*(t+3)^2+d*(t+3)^3)
 -3*(a+b*(t+2)+c*(t+2)^2+d*(t+2)^3)
 +3*(a+b*(t+1)+c*(t+1)^2+d*(t+1)^3)
 -(a+b*t+c*t^2+d*t^3) = 6*d := by grind

/-- The three distinct scale leading term is inside the error cutoff. -/
theorem threeScaleMargin (p q r s m : Int) (hp : 0<p) (hpq : p≤q)
 (hqr : 41*q≤r) (hs : 0≤s) (hm : 8≤m) :
    p+q+r-3-2*s-m < 2*r-2-s := by omega

/-- The first-join unjoined Taylor error cannot cancel the endpoint. -/
theorem baseTaylorMargin (s m : Int) (hs : 0≤s) (hs' : s≤7)
 (hm : 8≤m) : 40-2*s>40-2*s-m ∧ 80-7*s>40-2*s-m := by omega

/-- Distinct residues separate the three types of 41-adic valuation
numerators, after reducing digit powers to zero mod 41. -/
theorem distinctResidueRanges (f q c : Int)
 (hf : 2≤f) (hf' : f≤16) (hq : 1≤q) (hq' : q≤7)
 (hc : 16≤c) (hc' : c≤23) :
    f≠41-q ∧ f≠41-c ∧ 41-q≠41-c := by omega

end Bgs.NativeCubicDigitRankFinite

#print axioms Bgs.NativeCubicDigitRankFinite.firstEndpointSecondDifference
#print axioms Bgs.NativeCubicDigitRankFinite.secondDigit
#print axioms Bgs.NativeCubicDigitRankFinite.thirdDigit
#print axioms Bgs.NativeCubicDigitRankFinite.threeScaleMargin
#print axioms Bgs.NativeCubicDigitRankFinite.baseTaylorMargin
#print axioms Bgs.NativeCubicDigitRankFinite.distinctResidueRanges
