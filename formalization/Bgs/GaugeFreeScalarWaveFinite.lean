import Lean

/-! Bounded radial algebra only; no weak convergence, distributional PDE,
stationary measures, Stieltjes uniqueness, or differentiation formalized. -/
namespace Bgs.GaugeFreeScalarWaveFinite

theorem radiusDenominator (a b : Rat) :
    (b+a)^2-(b-a)^2 = 4*a*b := by grind

theorem ratePrefactor (a b : Rat) (h : b^2-a^2 ≠ 0) :
    ((b+a)^2-(b-a)^2)^2 / (4*(b-a)*(b+a))
      = (4*a^2*b^2)/(b^2-a^2) := by grind

theorem characteristicMixture (a b La Lb : Rat) (hn : b^2-a^2 ≠ 0) :
    (((b+a)+(b-a))^2*La-((b+a)-(b-a))^2*Lb) /
      (4*(b-a)*(b+a)) = (b^2*La-a^2*Lb)/(b^2-a^2) := by grind

theorem mixtureSubtract (a b La Lb Ea Eb : Rat) (_h : b^2-a^2 ≠ 0) :
    (b^2*Ea-a^2*Eb)/(b^2-a^2) +
      (b^2*(La-Ea)-a^2*(Lb-Eb))/(b^2-a^2)
      = (b^2*La-a^2*Lb)/(b^2-a^2) := by grind

#print axioms radiusDenominator
#print axioms ratePrefactor
#print axioms characteristicMixture
#print axioms mixtureSubtract
end Bgs.GaugeFreeScalarWaveFinite
