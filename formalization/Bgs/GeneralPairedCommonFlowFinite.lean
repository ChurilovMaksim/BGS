import Std
/-! Finite alternating-form/translation kernels for the general paired theorem.
The smooth Fourier estimates and compact-time flow comparison are analytic. -/
namespace Bgs.GeneralPairedCommonFlowFinite

/-- Each component symplectic diagonal pairing vanishes exactly. -/
theorem selfAlternating (a b : Int) : a*b-b*a=0 := by grind

/-- The extra high label does not affect the directional phase. -/
theorem invariantShift (a b x y : Int) :
  a*(y+b)-b*(x+a)=a*y-b*x := by grind

/-- Same property under two symplectic component pairs, no bound on labels. -/
theorem invariantShiftTwo (a b c d x y z w : Int) :
  a*(y+b)-b*(x+a)+c*(w+d)-d*(z+c)=a*y-b*x+c*w-d*z := by grind

/-- Incoming transpose and generator minus signs cancel. -/
theorem incomingSigns (s : Int) : -(-s)=s := by omega

/-- The exponent inequality for a ceiling-defined residual alphabet. -/
theorem diagonalDivisor (n j m : Int) (h : j*m≥n) :
    j*(n-m)≤(j-1)*n := by grind

/-- Ceiling upper bound with denominators cleared, from j(m−1)<n. -/
theorem diagonalCeiling (n j m : Int) (h : j*(m-1)<n) :
    j*m≤n+j := by grind

end Bgs.GeneralPairedCommonFlowFinite
#print axioms Bgs.GeneralPairedCommonFlowFinite.selfAlternating
#print axioms Bgs.GeneralPairedCommonFlowFinite.invariantShift
#print axioms Bgs.GeneralPairedCommonFlowFinite.invariantShiftTwo
#print axioms Bgs.GeneralPairedCommonFlowFinite.incomingSigns
#print axioms Bgs.GeneralPairedCommonFlowFinite.diagonalDivisor
#print axioms Bgs.GeneralPairedCommonFlowFinite.diagonalCeiling
