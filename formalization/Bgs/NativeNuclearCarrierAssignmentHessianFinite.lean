import Lean

/-! Finite rational scalar identities. Birkhoff optimization, Schatten duality,
    circle geometry and analytic derivatives are proved in the source companion. -/
namespace Bgs.NativeNuclearCarrierAssignmentHessianFinite

theorem assignmentDeficitIdentity (s t T : Rat) (h : T=s+t) :
    T-s=t := by grind

theorem nuclearBudget (H J C Kerror E : Rat)
    (hE : E ≤ 2*H+C+Kerror+J)
    (hK : Kerror ≤ 2*H) :
    E ≤ 4*H+C+J := by grind

theorem adjacentDifferenceBudget (a b : Rat) (h : 0 ≤ (a+b)^2) :
    (b-a)^2 ≤ 2*(a^2+b^2) := by grind

theorem nativeCoefficientFloor :
    2*((9 : Rat)/20)^2 = (81 : Rat)/200 := by grind

theorem hessianScale (N m T : Rat) :
    ((N*m)^2)*N*T=N^3*m^2*T := by grind

end Bgs.NativeNuclearCarrierAssignmentHessianFinite
