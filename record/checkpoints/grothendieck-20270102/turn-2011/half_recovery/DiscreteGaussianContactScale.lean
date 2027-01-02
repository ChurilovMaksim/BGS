import Std
-- γ=1+a'−2a with a'=δ/8 and a=1/2−δ/8 (integer-scaled version).
theorem centerGrowthNumerator (d : Int) : 8 + d - 2*(4-d) = 3*d := by grind
-- The growth exponent 3δ/8 is strictly smaller than δ.
theorem growthBelowTaylor (d : Int) (h : 0 < d) : 3*d < 8*d := by omega
-- Gevrey s=6/5, cutoff N²: 2(1−1/s)=1/3<1/2.
theorem geveryExternalExponent : (2:Nat)*1*2 < 6 := by decide
-- Fixed exponent comparison for cubic degree and relaxed discarded degree.
theorem highDegreeGap (k : Int) : 7*k-k = 6*k := by grind
#print axioms centerGrowthNumerator
#print axioms growthBelowTaylor
#print axioms geveryExternalExponent
#print axioms highDegreeGap
