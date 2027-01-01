import Std
/-! Exact finite gates for density, angular rotations and multiplicities; not the continuum theorem. -/
namespace SinglePassiveSign
def cap (r x:Rat) := (1-r)/(1+r+2*x)
def pl (r x:Rat) := (1-r)/(1+r-2*x)
def mn (r x:Rat) := (1-r)/(1+r+2*x)
theorem finitePair : min (pl (13/36) (1/3)) (mn (13/36) (1/3))=cap (13/36) (1/3) := by decide +kernel
theorem axialEqual : pl (1/4) 0=mn (1/4) 0 := by decide +kernel
theorem radialDeficit : cap (1/4) 0=3/5 := by decide +kernel
theorem inverseBound : (1/4:Rat)=(1-(3/5))/(1+3/5) := by decide +kernel
theorem axialPhase : ((1/2:Rat)^2+(-1/2:Rat)^2)/2=1/4 := by decide +kernel
theorem vacuumIsNotUnit : cap 1 0=0 := by decide +kernel
theorem unitNoLoss : cap 0 0=1 := by decide +kernel
theorem labelWeightNormalization : (3:Rat)*(1/3)=1 := by decide +kernel
theorem crossingLift (p q : Int) (hp : -1≤p-q) (hq:p-q≤1) : q-1≤p ∧ p≤q+1 := by omega
theorem simpleIfZeroExtra (n k:Nat) (h:n+k=n): k=0 := by omega
#print axioms finitePair
#print axioms axialEqual
#print axioms radialDeficit
#print axioms inverseBound
#print axioms axialPhase
#print axioms vacuumIsNotUnit
#print axioms unitNoLoss
#print axioms labelWeightNormalization
#print axioms crossingLift
#print axioms simpleIfZeroExtra
end SinglePassiveSign
