import Lean

/-! Finite algebraic kernels for canonical Gram and projective distance.
No operator or continuity theorem is formalized. -/
namespace Bgs.NativeAutomaticStationaryDPPContinuousGaugeFinite

theorem hsDistance (p q z : Rat) (hp : p=1) (hq : q=1) :
    p+q-2*z=2-2*z := by grind

theorem rankOneNorm (p q r : Rat) (h : p+q+r=1) :
    p*p+q*q+r*r+2*p*q+2*p*r+2*q*r=1 := by grind

theorem traceBlocks (p q r : Rat) :
    p+(q+r)=(p+q)+r := by grind

theorem gaugeSign (x : Rat) : (-x)*(-x)=x*x := by grind

theorem nonzeroNorm (p : Rat) (h : p>1/2) : p>0 := by grind

theorem diagonalCountercontrol (r : Rat) (h : r>0) : r≠0 := by grind

#print axioms hsDistance
#print axioms rankOneNorm
#print axioms traceBlocks
#print axioms gaugeSign
#print axioms nonzeroNorm
#print axioms diagonalCountercontrol
end Bgs.NativeAutomaticStationaryDPPContinuousGaugeFinite
