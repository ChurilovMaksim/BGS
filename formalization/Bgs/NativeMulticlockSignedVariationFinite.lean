import Lean

/-! Scoped finite two-value sign-tag and normalization kernels. No analytic
Laguerre coefficient estimates or physical statistics are formalized. -/
namespace Bgs.NativeMulticlockSignedVariationFinite

def pos (a : Rat) : Rat := if 0≤a then a else 0

theorem tagMass (a : Rat) : pos a+pos (-a)=a.abs := by
  simp only [pos, Rat.abs]
  grind

theorem tagIsometry (a b : Rat) :
    (pos a-pos b).abs+(pos (-a)-pos (-b)).abs=(a-b).abs := by
  simp only [pos, Rat.abs]
  grind

theorem productTwoL1 (a b c d : Rat) :
    (a.abs+b.abs)*(c.abs+d.abs)=a.abs*c.abs+a.abs*d.abs+b.abs*c.abs+b.abs*d.abs := by grind

theorem normalizationCost (E a b : Rat) (h1 : a≤E) (h2 : b≤E) :
    a+b≤2*E := by grind

end Bgs.NativeMulticlockSignedVariationFinite
