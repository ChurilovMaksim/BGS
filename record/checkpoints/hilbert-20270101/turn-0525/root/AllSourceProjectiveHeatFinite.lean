import Lean

/-! Exact bounded algebra for the projective-heat proof, not a purported
formalization of infinite dimensional probability or the character limit. -/
namespace Bgs.AllSourceProjectiveHeatFinite

theorem radialMean (u v r : Rat) (h : u = v+r) :
    r*(u-v)=r*r := by grind

theorem radialVariance (u v r : Rat) (h : u = v^2+2*v*r) :
    r^2*u=r^2*v^2+2*v*r^3 := by grind

theorem squareDifference (x y : Rat) :
    x^2-y^2=(x-y)*(x+y) := by grind

theorem realCovarianceRecover (a b c d : Rat) :
    (a+c)/2+(a-c)/2=a ∧ (b+d)/2-(b-d)/2=d := by grind

theorem driftCap (a b : Rat) :
    (a+b)^2= a^2+2*a*b+b^2 := by grind

theorem dampingCompatibility (p q r : Rat) :
    p*q*r = (p*q)*r := by grind

theorem entryNormScale (d e : Rat) :
    d*(d*e) = d^2*e := by grind

theorem normalizedMaximum (a b c d : Rat) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (hab : a ≤ b) (hcd : c ≤ d) :
    a*c ≤ b*d := by
  have hb : 0 ≤ b := by grind
  have hd : 0 ≤ d := by grind
  have h1 : a*c ≤ b*c := Rat.mul_le_mul_of_nonneg_right hab hc
  have h2 : b*c ≤ b*d := Rat.mul_le_mul_of_nonneg_left hcd hb
  grind

theorem twoReferenceDistance (a b c : Rat) (h1 : a ≤ b+c) (h2 : b ≤ a+c) :
    a-b ≤ c ∧ b-a ≤ c := by grind

#print axioms radialMean
#print axioms radialVariance
#print axioms squareDifference
#print axioms realCovarianceRecover
#print axioms driftCap
#print axioms dampingCompatibility
#print axioms entryNormScale
#print axioms normalizedMaximum
#print axioms twoReferenceDistance
end Bgs.AllSourceProjectiveHeatFinite
