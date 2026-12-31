import Lean

/-! Bounded exact rational formulas only, not character theory,
Dirichlet distributions, interpolation or the analytic rate comparison. -/
namespace Bgs.GaugeFreeMultiholeFinite

theorem fourthIncrement (x y : Rat) :
    x*x*x*x-y*y*y*y = (x*x-y*y)*(x*x+y*y) := by grind

theorem cancellation (q d e D E : Rat) (_hD : D ≠ 0) (hE : E ≠ 0) :
    (3*(q+d)^2+6*e)/E - 3*q^2/E - 6*q*d/(D*D)
      = (3*d*d+6*e)/E - 6*q*d*(E/(D*D)-1)/E := by grind

theorem casimirNormalization (n c : Rat) (hn : n ≠ 0) (hp : n+1 ≠ 0) :
    c/(n*(n+1))*(n+1)/n = c/(n*n) := by grind

theorem centeredUniformFactor (x y : Rat) (hx : x ≠ 0) :
    (y/x) * x = y := by grind

#print axioms fourthIncrement
#print axioms cancellation
#print axioms casimirNormalization
#print axioms centeredUniformFactor
end Bgs.GaugeFreeMultiholeFinite
