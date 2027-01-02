import Lean
/-! Exact scalar Schur/shear and scale arithmetic; not the analytic FUP. -/
namespace Bgs.NonseparableFUPFinite
theorem schurExpansion (a b c B p q x1 x2 y1 y2 : Rat)
    (hp : B*p=b) (hq : B*q=c) :
    (a-B*p*q)*x1*y1+B*(x2+p*x1)*(y2+q*y1)
      =a*x1*y1+b*x1*y2+c*x2*y1+B*x2*y2 := by grind
theorem fastProjectedExtent (a b t : Rat) (ha : a≤b) (_ht : 0≤t) : a+t≤b+t := by grind
theorem slowHoleGuard (offset slope fast width slow : Rat)
    (ho : offset+slope*fast≤width) (hs : slow+width≤1) :
    offset+slope*fast+slow≤1 := by grind
theorem fastRescalePositive (A θ : Rat) (hA : 1/2<A) (hθ : θ<1/2) :
    0<1-2*θ ∧ (1-2*θ)/2<A-θ := by grind
theorem cotlarPower (A θ : Rat) (h : θ<1-A) : 0<1-θ-A := by grind
theorem phaseErrorExponent (d θ : Rat) (h : d/2+1<(d+3)*θ) :
    0<(d+3)*θ-(d/2+1) := by grind
theorem amplitudeErrorExponent (d θ : Rat) (hθ : θ<1/2)
    (h : d/2+1<(d+3)*θ) :
    0<(d+1)*θ-d/2 := by grind
theorem singularPivotLinear (B x : Rat) (h : B=0) :
    B*x=0 := by grind
#print axioms schurExpansion
#print axioms fastProjectedExtent
#print axioms slowHoleGuard
#print axioms fastRescalePositive
#print axioms cotlarPower
#print axioms phaseErrorExponent
#print axioms amplitudeErrorExponent
#print axioms singularPivotLinear
end Bgs.NonseparableFUPFinite
