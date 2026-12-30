import Lean

/-! Finite algebraic kernels for positive Poisson triple decomposition.
Analytic Fourier expansions, matrix positivity and asymptotic bounds are
proved in the accompanying note, not formalized here. -/
namespace Bgs.NativePositiveCubicPalmGramFinite

/-- Trigonometric cyclic kernel numerator after eliminating cosine products. -/
theorem polynomialFactor (q s1 : Rat) :
  1-3*q^2+4*q^3-3*q^4+q^6-2*q^2*(1-q)^2*s1
  =(1-q)^2*(q*(3*(1+q^2)-2*q*s1)+(1-q)^2*(q^2+q+1)) := by grind

/-- Baseline normalization after cancelling D. -/
theorem baselineNumerator (q : Rat) :
    3*q*(1+q)+(1+q^3)=(1+q)^3 := by grind

/-- Centered square expansion under normalized mean. -/
theorem centeredCube (x : Rat) :
    (x-1)^2*(x+2)=x^3-3*x+2 := by grind

/-- The noncommutative trace identity after reducing cyclic terms to scalars. -/
theorem positiveSplit (dr gr rr : Rat) (h : gr=dr+rr) :
    3*dr+rr=2*dr+gr := by grind

/-- Denominator sum eliminates the mixed trigonometric terms. -/
theorem denominatorSum (dx dy dz d0 q s1 : Rat)
    (h : dx+dy+dz=3*d0-2*q*s1) :
    q*(dx+dy+dz)=3*q*d0-2*q*q*s1 := by grind

/-- Fourier convolution common numerator. -/
theorem threeRegion (q a b : Rat) :
    a+b+(1+q+q^2)*(q*a-b)=(1+q+q^2+q^3)*a-(q+q^2)*b := by grind

/-- If the Palm conditional mean ≥ X/4 and X≥8, its excess ≥ X/8. -/
theorem palmThreshold (h x : Rat) (h1 : x/4≤h) (h2 : 8≤x) : x/8≤h-1 := by grind

/-- Combine two positive excesses with the explicit constant 64. -/
theorem excessBudget (v e : Rat) (hv : 0≤v) : 10*v+64*e≤64*(2*v+e) := by grind

#print axioms polynomialFactor
#print axioms baselineNumerator
#print axioms centeredCube
#print axioms positiveSplit
#print axioms denominatorSum
#print axioms threeRegion
#print axioms palmThreshold
#print axioms excessBudget
end Bgs.NativePositiveCubicPalmGramFinite
