import Lean

/-! BGS-TRACE-2021. Finite kernels for the canonical window, its cubic
coefficients and paired weight arithmetic, and the explicit near-flat
budget. The formal logarithm argument, root bracketing and gap limit
remain analytic results in the associated proof. -/
namespace Bgs.MaximalZeroPrefixFourClockFinite

/-- All four cubic clocks are in the open canonical window and neither
a quadratic frequency nor a term of degree at least 4d can contribute. -/
theorem fourClockWindow (d : Nat) (hd : 4 ≤ d) :
    4*(2*d+2) < 5*(2*d+1) ∧ 5*(2*d+1) < 4*(3*d) ∧
    4*(3*d+3) < 7*(2*d+1) ∧ 7*(2*d+1) < 4*(4*d) := by omega

/-- The window statement fails at d=3: a quartic clock still lies inside. -/
theorem sevenBoundary : 5*7 < 4*12 ∧ 4*12 < 7*7 ∧ 12=4*3 := by decide

/-- Middle coefficients of AC+A^3/3 after abstracting conjugation
to a second variable and clearing the binomial coefficient 3. -/
theorem innerCubic (x y l : Rat) :
    x*l-x*x*l*y=l*x*(1-x*y) ∧
    l*l*x*y*y-l*l*y= -(l*l*y)*(1-x*y) := by constructor <;> grind

/-- Paired outer and inner clock squares, with denominators 2 cleared. -/
theorem pairedClockSquaring (u : Rat) :
    (3-3*u)^2+(3+3*u)^2=18*(1+u*u) ∧
    (3-u)^2+(3+u)^2=2*(9+u*u) := by constructor <;> grind

/-- Clearing the endpoint denominators for the two Blaschke derivative
bounds gives respectively N-a and N+a. -/
theorem phaseSpeedNumerators (d a : Rat) :
    (d+1)*(1-a)+d*(1+a)=2*d+1-a ∧
    (d+1)*(1+a)+d*(1-a)=2*d+1+a := by constructor <;> grind

/-- The two strict calibration sign bounds and the all-class cutoff
at a=9/10 expressed using positive integer denominators. -/
theorem calibrationCutoffs :
    3*8*7^2*8^2 > 8*9^4 ∧
    50*8*35^2*9^6 > 151*41^2*10^6 ∧ 151 > 3*50 := by decide

/-- At the conservative coefficient parameter A=3 the four-term
inverse budget and reference vector norm are 400 and at most 66. -/
theorem referenceBudget :
    1+7+7^2+7^3=400 ∧ 2*3^3+3*(2*3*8)=3*66 := by decide

/-- Exact error and the hard floor after clearing the denominators at
epsilon=10^(-9), with the range conditions used by the root bracketing. -/
theorem uniformFloorPrices :
    41*(10^9+1)<3*20*10^9 ∧ 4*400<10^9 ∧
    49*50*(132*1600*10^9+1600^2)<(10^9)^2 ∧
    40<10^9 ∧ 100*160<10^9 := by decide

end Bgs.MaximalZeroPrefixFourClockFinite

#print axioms Bgs.MaximalZeroPrefixFourClockFinite.fourClockWindow
#print axioms Bgs.MaximalZeroPrefixFourClockFinite.sevenBoundary
#print axioms Bgs.MaximalZeroPrefixFourClockFinite.innerCubic
#print axioms Bgs.MaximalZeroPrefixFourClockFinite.pairedClockSquaring
#print axioms Bgs.MaximalZeroPrefixFourClockFinite.phaseSpeedNumerators
#print axioms Bgs.MaximalZeroPrefixFourClockFinite.calibrationCutoffs
#print axioms Bgs.MaximalZeroPrefixFourClockFinite.referenceBudget
#print axioms Bgs.MaximalZeroPrefixFourClockFinite.uniformFloorPrices
