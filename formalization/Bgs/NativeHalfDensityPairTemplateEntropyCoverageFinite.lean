import Std
/-! Finite coverage count arithmetic only; no physical pressure or complex
phase asymptotics are formalized. -/
namespace Bgs.NativeHalfDensityPairTemplateEntropyCoverageFinite
/-- At most L templates with at most F targets each: the union count budget
is L*F regardless of overlap. -/
theorem libraryBudget (a b L F : Nat) (ha : a≤L) (hb : b≤F) : a*b≤L*F := Nat.mul_le_mul ha hb
/-- The exponentially small atypical-root mass is included only once; the
conditional good-root union budget is multiplied by the per-point cap. -/
theorem probabilityBudget (bad good cap count : Nat) (h : good≤count*cap) :
          bad+good≤bad+count*cap := by omega
/-- A nonzero target-library size exponent cost is additive in the signed
per-template exponent (denominator-free arithmetic of exponents). -/
theorem exponentMargin (s p c : Int) (h : s≤2*p+c) : 0≤2*p+c-s := by omega
end Bgs.NativeHalfDensityPairTemplateEntropyCoverageFinite
#print axioms Bgs.NativeHalfDensityPairTemplateEntropyCoverageFinite.libraryBudget
#print axioms Bgs.NativeHalfDensityPairTemplateEntropyCoverageFinite.probabilityBudget
#print axioms Bgs.NativeHalfDensityPairTemplateEntropyCoverageFinite.exponentMargin
