import Std
/-! Narrow signed pair/relative phase identities and cubic residual algebra.
The scaled smooth Fourier bounds and native gap are proved analytically. -/
namespace Bgs.PairedSineResidualFinite

/-- The transpose reverses the ordinary Weyl alternating pairing, and
    the reversed generator sign restores the physical incoming sign. -/
theorem transposePhase (a b c d : Int) :
  -((-a)*d-b*(-c)) = a*d-b*c := by grind

/-- Center-relative outgoing and incoming label sum. -/
theorem centerRelativePhase (k1 k2 n1 n2 j1 j2 : Int) :
  (k1*(n2-j2)-k2*(n1-j1))+(k1*j2-k2*j1)=k1*n2-k2*n1 := by grind

/-- Multiplication by the incoming label k does not change its pairing. -/
theorem incomingShift (k1 k2 j1 j2 : Int) :
  k1*(j2-k2)-k2*(j1-k1)=k1*j2-k2*j1 := by grind

/-- The leading cubic purely relative derivative cancels exactly. -/
theorem cubicPair (c d : Int) :
  (c-d)*(c-d)*(c-d)+d*d*d=c*(c*c-3*c*d+3*d*d) := by grind

/-- Splitting the coefficient difference leaves the signed pair sum. -/
theorem residualSplit (a b u v : Rat) : a*u+b*v=a*(u+v)+(b-a)*v := by grind

/-- The integrated paired error after substituting δ=M/(CN).
    Denominator-cleared, so no inverse conditions or field tactics needed. -/
theorem scaledBudget (delta m c n : Rat) (h : delta*c*n=m) :
  delta*delta*n*n*c*c=m*m := by grind

end Bgs.PairedSineResidualFinite
#print axioms Bgs.PairedSineResidualFinite.transposePhase
#print axioms Bgs.PairedSineResidualFinite.centerRelativePhase
#print axioms Bgs.PairedSineResidualFinite.incomingShift
#print axioms Bgs.PairedSineResidualFinite.cubicPair
#print axioms Bgs.PairedSineResidualFinite.residualSplit
#print axioms Bgs.PairedSineResidualFinite.scaledBudget
