import Lean
/-! Exact finite arithmetic of the gap count and inverse-moment transfer. -/
namespace Bgs.ShallowCountUIFinite

theorem shortFraction (m short long : Rat)
    (h : m-1=short+long) (hl : long≤m/2-1) : m≤2*short := by grind

theorem weightedTail (m short w : Rat) (h : m≤2*short) (hw : 0≤w) :
    w*m≤2*w*short := by
  have hh := Rat.mul_le_mul_of_nonneg_left h hw
  grind

theorem squareMean (a b : Rat) :
    2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by grind

theorem reciprocalSquareScale (a g : Rat) (ha : a≠0) (hg : g≠0) :
    a/(a*g^2)=1/g^2 := by grind

theorem countPower2 (m : Rat) :
    2*(1+(m-1)^2)-m^2=(m-2)^2 := by grind

theorem countPower3 (m : Rat) :
    4*(1+(m-1)^3)-m^3=3*m*(m-2)^2 := by grind

theorem balanceExponent (a p : Rat) (h : a*(3*p+2)=1) :
    1-2*a=3*p*a := by grind

#print axioms shortFraction
#print axioms weightedTail
#print axioms squareMean
#print axioms reciprocalSquareScale
#print axioms countPower2
#print axioms countPower3
#print axioms balanceExponent
end Bgs.ShallowCountUIFinite
