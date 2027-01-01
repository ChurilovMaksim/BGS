import Std
/-! Finite algebraic kernels for the dimension-free Wick product and depth exponents. -/
namespace DimensionFreeWickProductFinite
/-- Cross term in a two-entry quadratic expression is controlled by a square. -/
theorem crossWickIdentity (a b : Rat) : a*a+b*b-2*a*b=(a-b)*(a-b) := by grind
/-- Three Wick pairings of a one-coordinate real standard Gaussian fourth moment. -/
theorem threePairings (v : Rat) : v+v+v=3*v := by grind
/-- Exact depth loss exponent for one-family covariance domination. -/
theorem singleDepthMargin (g : Rat) : g/8-g/100=23*g/200 := by grind
/-- Exact depth loss exponent when two covariance layers are paired. -/
theorem pairDepthMargin (g : Rat) : g/8-2*g/100=21*g/200 := by grind
end DimensionFreeWickProductFinite
