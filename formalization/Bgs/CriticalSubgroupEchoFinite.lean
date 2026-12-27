import Std

/-! Narrow exact phase and denominator-cleared echo/charge algebra.
The translated-kick right-generator and fixed-symbol estimates are analytic. -/
namespace Bgs.CriticalSubgroupEchoFinite

/-- The ordinary half-Weyl product exponent exactly splits. -/
theorem weylProductExponent (x a b c d : Int) :
  2*b*x+a*b+2*d*(x+a)+c*d =
  2*(b+d)*x+(a+c)*(b+d)+(a*d-b*c) := by grind

/-- The bare scalar commutator at v0=(0,1), w=(-4,3). -/
theorem barePhase (h : Int) :
  0*(3*h)-h*(-4*h)=4*h*h := by grind

/-- The scalar of the first commutator cancels from the second. -/
theorem secondScalarCancellation (a b c : Int) :
  a+(b+c)-a+(-b-c)=0 := by omega

/-- The two nonzero directional derivatives of the literal stripe multiply. -/
theorem stripeFactor : (-1 : Int)*(-7)=7 := by decide

/-- Denominator-cleared bound for the integrated error budget. -/
theorem integratedBudget (eta delta n k : Rat) (h : k=n*eta*delta) :
  n*(eta*delta*eta+eta*delta*delta)=k*(eta+delta) := by grind

/-- Critical bound: the cubic Taylor loss equals twice the bounded scale
    times the vanishing shift. -/
theorem criticalBudget (n eta k : Rat) (h : k=n*eta*eta) :
  n*eta*eta*(eta+eta)=2*k*eta := by grind

/-- Sum of squares is positive under unequal total charge. -/
theorem unequalChargeSquares (a b c : Int) (h : a+b+c≠0) :
  0<a*a+b*b+c*c := by
  have sqnonneg (x : Int) : 0≤x*x := by
    by_cases h0 : 0≤x
    · exact Int.mul_nonneg h0 h0
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have sqpos (x : Int) (hx : x≠0) : 0<x*x := by
    by_cases h0 : 0<x
    · exact Int.mul_pos h0 h0
    · have h1 : 0<(-x)*(-x) := Int.mul_pos (by omega) (by omega)
      grind
  have ha := sqnonneg a
  have hb := sqnonneg b
  have hc := sqnonneg c
  by_cases h1 : a=0
  · by_cases h2 : b=0
    · have h3 : c≠0 := by omega
      have hp := sqpos c h3
      omega
    · have hp := sqpos b h2
      omega
  · have hp := sqpos a h1
    omega

end Bgs.CriticalSubgroupEchoFinite
#print axioms Bgs.CriticalSubgroupEchoFinite.weylProductExponent
#print axioms Bgs.CriticalSubgroupEchoFinite.barePhase
#print axioms Bgs.CriticalSubgroupEchoFinite.secondScalarCancellation
#print axioms Bgs.CriticalSubgroupEchoFinite.stripeFactor
#print axioms Bgs.CriticalSubgroupEchoFinite.integratedBudget
#print axioms Bgs.CriticalSubgroupEchoFinite.criticalBudget
#print axioms Bgs.CriticalSubgroupEchoFinite.unequalChargeSquares
