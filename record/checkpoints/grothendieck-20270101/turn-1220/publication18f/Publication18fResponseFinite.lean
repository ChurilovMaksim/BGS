import Lean
/-! Finite rational support and normalization constituents of 18f only.
This does not formalize Bessel asymptotics, deterministic selection or universality. -/
namespace Bgs.Publication18fResponseFinite

theorem nonnegativeHarmonic (t l j : Rat) (ht : 5/4≤t) (hl : 5/4≤l) (hj : 0≤j) :
  1/8<t+j*l := by
  have h0 : 0≤l := by grind
  have h1 : 0≤j*l := Rat.mul_nonneg hj h0
  grind

theorem negativeHarmonic (t l j : Rat) (ht : t≤7/4) (hl : 5/4≤l) (hj : j≤-2) :
  t+j*l< -1/8 := by
  have h0 : 0≤l := by grind
  have h1 : 0≤-2-j := by grind
  have h2 : 0≤(-2-j)*l := Rat.mul_nonneg h1 h0
  grind

theorem normalizedMass (m den : Rat) (hd : den≠0) : (m/den)*den=m := by grind

theorem bandIntegralLedger : (16:Rat)*2*(1/4)*(1/3)=8/3 := by decide +kernel

theorem positiveResponse (m q : Rat) (hm : 0<m) (hq : 0<q*q) : 0<m*(q*q) := Rat.mul_pos hm hq

#print axioms nonnegativeHarmonic
#print axioms negativeHarmonic
#print axioms normalizedMass
#print axioms bandIntegralLedger
#print axioms positiveResponse
end Bgs.Publication18fResponseFinite
