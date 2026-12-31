import Lean
namespace Bgs.LocalScalarChartFinite
theorem chart_tail : 570*990>550*1000 := by decide
theorem chart_curv : 800*990>550*1000 := by decide
theorem chart_tangent : (400:Nat)+230>600 := by decide
theorem chart_moment_margin : (600:Nat)>570 := by decide
theorem chart_coarse : (420:Nat)+561<1000 := by decide
theorem chart_synthesis_factor : (3:Nat)>2 := by decide
#print axioms chart_tail
#print axioms chart_curv
#print axioms chart_tangent
#print axioms chart_moment_margin
#print axioms chart_coarse
#print axioms chart_synthesis_factor
end Bgs.LocalScalarChartFinite
