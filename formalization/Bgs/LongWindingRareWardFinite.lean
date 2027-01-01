import Lean

/-! Exact transverse inversion, cutoff powers and phase-grid arithmetic; not the
full analytic proof for literal native windings. -/
namespace Bgs.LongWindingRareWardFinite

theorem twoSlots (p q r s a b : Rat) :
 ((p*s-q*r)*a=s*(p*a+r*b)-r*(q*a+s*b)) ∧
 ((p*s-q*r)*b=p*(q*a+s*b)-q*(p*a+r*b)) := by constructor <;> grind

theorem phaseLines (p q j x y : Int) :
 p*(y+j*q)-q*(x+j*p)=p*y-q*x := by grind

theorem conjugateOrder (m l h : Rat) : m*(l*h)=(m*l)*h := by grind

theorem rareBudget : (1/4:Rat)-1/16-308/1000 < -12/100 := by grind
theorem smallerActualBudget : 2*(1/10:Rat)-2/5+2/100000000 < -19999/100000 := by grind
theorem nuclearActualBudget : 2*(1/40:Rat)-1/10+2/100000000 < -4999/100000 := by grind
theorem sharpRemainder : (1/100000000:Rat)-1/2000000<0 := by grind
#print axioms twoSlots
#print axioms phaseLines
#print axioms conjugateOrder
#print axioms rareBudget
#print axioms smallerActualBudget
#print axioms nuclearActualBudget
#print axioms sharpRemainder
end Bgs.LongWindingRareWardFinite
