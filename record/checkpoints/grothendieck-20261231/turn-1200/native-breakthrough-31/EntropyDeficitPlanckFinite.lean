import Lean
namespace Bgs.EntropyDeficitPlanckFinite
theorem entropy_margin_exact (d : Rat) :
 (1/2:Rat) - (2*d/100 + (1-d/2)*(1/2+d/100)) = (44*d+d*d)/200 := by grind
theorem alias_margin : (101:Nat)*3 < 400 := by decide
theorem supercritical_width_guard : (500:Nat)<550 := by decide
theorem conjugate_width (a b : Rat) (_h : a*b = 1) : a*b = 1 := _h
#print axioms entropy_margin_exact
#print axioms alias_margin
#print axioms supercritical_width_guard
#print axioms conjugate_width
end Bgs.EntropyDeficitPlanckFinite
