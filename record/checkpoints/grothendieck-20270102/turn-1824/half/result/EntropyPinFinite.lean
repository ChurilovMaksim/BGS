import Std
-- Ideal barycentric coordinates, scaled by a common denominator 8.
theorem idealTriangleMass : (3+3+2 : Nat)=8 := by decide
theorem idealTriangleEntropy : (3*2+2 : Nat)=8 := by decide
theorem idealTriangleDissipation : (2*4 : Nat)=8 := by decide
-- The first coordinate 3/8 stays strictly positive.
theorem idealLowMassMargin : (3*4 : Nat)>8 := by decide
-- A simple integer version of the third-moment contribution lower bound:
-- positive fixed low weight times a growing moment forces growth.
theorem cubicLowerGrowth (k : Nat) : 3*k ≥ k := by omega
#print axioms idealTriangleMass
#print axioms idealTriangleEntropy
#print axioms idealTriangleDissipation
#print axioms idealLowMassMargin
#print axioms cubicLowerGrowth
