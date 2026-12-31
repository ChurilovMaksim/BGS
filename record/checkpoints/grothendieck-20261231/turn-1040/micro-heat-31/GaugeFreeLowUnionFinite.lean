import Lean

/-! Bounded rational identities only, not the analytic hyperbolic/Poisson
estimates or the native signed character series. -/
namespace Bgs.GaugeFreeLowUnionFinite

theorem unionWedge (x y p q : Rat) :
   (x*p-y*q)+(x*q-y*p)-(x*p*q-y*p*q)
      = (x-y)*(p+q-p*q) := by grind

theorem unionComplement (p q : Rat) :
    p+q-p*q = 1-(1-p)*(1-q) := by grind

theorem radialPrefactor (A C : Rat) :
   (1-A*C)^2 - (1-A*A)*(1-C*C) = (A-C)^2 := by grind

theorem doubleAngleRatio (u v : Rat) (hu : u ≠ 0) (hv : v ≠ 0) :
    4*u*u/(v*(2*u*(v+1))) = (2*u)/(v*(v+1)) := by grind

#print axioms unionWedge
#print axioms unionComplement
#print axioms radialPrefactor
#print axioms doubleAngleRatio
end Bgs.GaugeFreeLowUnionFinite
