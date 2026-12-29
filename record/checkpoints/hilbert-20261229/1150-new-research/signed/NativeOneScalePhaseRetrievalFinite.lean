import Std
/-! Narrow algebraic kernel. Holomorphic continuation, random measures and asymptotic calibration are not axioms of this file. -/
namespace Bgs.OneScalePhaseRetrieval

/- At half-odd exponent a loop reverses only the singular contribution. -/
theorem isolateMonodromy (s b : Int) : (-s+b) - (s+b) = -2*s := by omega
theorem equalTwoGerms (s t b c : Int) (h0 : s+b=t+c) (h1 : -s+b= -t+c) :
    s=t ∧ b=c := by omega
theorem noAbsorption (s b : Int) (hs : s≠0) : -s+b≠s+b := by omega
theorem arbitraryAnalyticBackground (s t : Int×Int) :
    ((-s.1+t.1)-(s.1+t.1),(-s.2+t.2)-(s.2+t.2))=(-2*s.1,-2*s.2) := by
   simp only [Prod.mk.injEq]; constructor <;> omega
/- Cross-multiplied tensor Stieltjes evaluation at (1,1), masses (1,1)/(2,2) vs (1,2)/(2,1). -/
theorem differentJointSameMargins : 3*3+2*2 ≠ 3*2+2*3 := by decide
theorem multiplicityPositive (m : Nat) (h : m>0) : 1≤m := by omega
theorem exactCauchyPair (u v : Int) :
    (1+1*u)*(1+2*v)-(1+1*v)*(1+2*u)=v-u := by grind
end Bgs.OneScalePhaseRetrieval
#print axioms Bgs.OneScalePhaseRetrieval.isolateMonodromy
#print axioms Bgs.OneScalePhaseRetrieval.equalTwoGerms
#print axioms Bgs.OneScalePhaseRetrieval.noAbsorption
#print axioms Bgs.OneScalePhaseRetrieval.arbitraryAnalyticBackground
#print axioms Bgs.OneScalePhaseRetrieval.differentJointSameMargins
#print axioms Bgs.OneScalePhaseRetrieval.multiplicityPositive
#print axioms Bgs.OneScalePhaseRetrieval.exactCauchyPair
