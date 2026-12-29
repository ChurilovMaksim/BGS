import Lean
/-! Finite algebra in the mesoscopic fused-charge proof. Real calculus and
probability inequalities are not claimed as formalized. -/
namespace Bgs.MesoscopicFusedScreeningFinite

/-- The polynomial divided
 difference in the flat Jacobi integration-by-parts identity. -/
theorem pairWardFactor (x y : Rat) :
 (x-y)*(x+y-x*x-x*y-y*y) = x*x*(1-x)-y*y*(1-y) := by grind

/-- Reflecting the odd cubic field kills its expectation, not its absolute value. -/
theorem oddCubic (x : Rat) : (1+(-x)*(-x))*(-x) = -((1+x*x)*x) := by grind

theorem exactTangent (x c : Rat) :
 x*x - (c*c+2*c*(x-c)) = (x-c)*(x-c) := by grind

/-- Ward finite elimination for the bias in the Jacobi centered
variance. Here h is Var(p_1), t is E(p_2), and E(p_1)=k/2. -/
theorem jacobiVarianceBias (b k h t : Rat)
 (hw : (24 + 8*b*k-12*b)*t = (8+4*b*k-4*b)*k-b*k*k-4*b*h) :
 (24+8*b*k-12*b)*(8*t-3*k)=(4*b-8)*k-32*b*h := by
 have hr:=congrArg (fun z : Rat => 8*z) hw
 grind

/-- Squared bilayer and quartic edge coefficient (all branches are finite). -/
theorem balancedLayers (m b : Rat) :
 (2*m)*(2*m)*(b*b*b*b)=4*(m*m*(b*b*b*b)) := by grind

end Bgs.MesoscopicFusedScreeningFinite
#print axioms Bgs.MesoscopicFusedScreeningFinite.pairWardFactor
#print axioms Bgs.MesoscopicFusedScreeningFinite.oddCubic
#print axioms Bgs.MesoscopicFusedScreeningFinite.exactTangent
#print axioms Bgs.MesoscopicFusedScreeningFinite.jacobiVarianceBias
#print axioms Bgs.MesoscopicFusedScreeningFinite.balancedLayers
