import Lean

/-! Finite rational error accounting only. The Fourier/BV estimates,
    analytic circle fields and asymptotic cutoff limit are not formalized. -/
namespace Bgs.NativeMulticarrierBraggFinite

theorem aliasIndex (q r n j k : Int) :
    (q*n+j)+(r*n+k)=(q+r)*n+(j+k) := by grind

theorem convolutionBudget (actual : Rat) (e f g : Rat)
    (h : actual ≤ e*(1+f)+f+g) :
    actual ≤ e+f+e*f+g := by grind

theorem oppositeCarrierBudget (actual e : Rat)
    (h : actual ≤ e*(1+e)+e) :
    actual ≤ 2*e+e^2 := by grind

theorem noCutoffOnlyError (n h q : Rat) :
    n*h*q = q*n*h := by grind

theorem criticalClusterScaling (m n h : Rat)
    (h1 : m=n*h) : m^2*h=(n^2)*h^3 := by grind

end Bgs.NativeMulticarrierBraggFinite
