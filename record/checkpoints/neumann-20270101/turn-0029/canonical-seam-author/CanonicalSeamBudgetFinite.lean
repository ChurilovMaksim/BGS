import Std
/-! Finite algebra/budgets of 82698a05; not a formalization of physical absolute continuity, WKB, or Anosov charts. -/
namespace BGS.CanonicalSeam
/-- Nonzero bounded base-mean corrections must be retained, rather than charged absolutely. -/
theorem centeredVariancePair (x y m : Int) : (x-m)*(y-m)=x*y-m*y-x*m+m*m := by
  simp only [Int.sub_mul, Int.mul_sub]; omega
/-- Proved separately for each shore: the first variation leaves the opposite endpoint undisturbed. -/
theorem twoIndependentFirstVariations (x y : Int) :
 (1+x)*(1+y)=1+x+y+x*y := by simp only [Int.add_mul,Int.mul_add,Int.one_mul,Int.mul_one];omega
/-- One-sided spatial variation is unitary-covariant: only the two actual outer edges survive in a strip telescope. -/
theorem twoEdgeTelescopes (c p q r : Int) : (q-p+c)+(r-q-c)=r-p := by omega
/-- Two original clock halves can have opposite overhangs, although the sum is nonnegative. -/
theorem chronologicalOverhangs (i j k m : Int) (hi : 2*i≥m) (hj : 2*j≥m) :
 (i-k)+(k+j-m)=i+j-m ∧ (i-k)+(k+j-m)≥0 := by omega
/-- Shift of the second rail preserves the total multiplicity but can reverse the local gap sign. -/
theorem shiftedEndOverhangs (a b t : Int) : (a-t)+(b+t)=a+b := by omega
/-- On the quarter-power exponent unit scale, the two 3/4 endpoints win by 1/2 over the canonical threshold. -/
theorem twoEndpointClockMargin (freeroots clocks scale win : Int)
 (h1 : freeroots=8) (h2 : clocks=4) (h3 : scale=8) (h4 : win=3) :
   freeroots+clocks-scale-2*win = -2 := by omega
/-- Explicit bunching coefficient < .77. Fourth power uses no floating-point arithmetic. -/
theorem threeQuarterConeGuard : (6:Nat)^7 * 4^4 * 100^4 < 121^4 * 77^4 := by decide
/-- A single endpoint 3/4 loss cannot pay the band-clock multiplicity by itself. -/
theorem oneEndpointNegative : (8: Int)+4-8-3>0 := by decide
/-- Tiny Fourier interval at s=0 is retained, not divided by zero. -/
theorem realInputGuard (x n : Nat) (hx : x=0) : n*x=0 := by simp [hx]
/-- Distinct endpoint terms: actual order two coefficient is a product, not an arbitrary unmarked source. -/
theorem keptDiagonalMean (x m : Int) : x=m+(x-m) := by omega
#print axioms centeredVariancePair
#print axioms twoIndependentFirstVariations
#print axioms twoEdgeTelescopes
#print axioms chronologicalOverhangs
#print axioms shiftedEndOverhangs
#print axioms twoEndpointClockMargin
#print axioms threeQuarterConeGuard
#print axioms oneEndpointNegative
#print axioms realInputGuard
#print axioms keptDiagonalMean
end BGS.CanonicalSeam
