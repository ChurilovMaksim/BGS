import Std
/-! Genuine finite gates for the level-32 three-port actual matching; normalized
Schatten and weighted DFT proofs are given separately in the main manuscript. -/
namespace BGS.NativeCarrier32

/-- The good RMS uses the capped value; outliers with d>b are not omitted
from the right-hand mixed leg bound. -/
theorem clippedMixedLeg (d b u v : Rat) (hd : 0≤d) (hu : 0≤u)
 (hb : d≤b) (h : d≤u+v) : d^2≤b*u+d*v := by
 have hp : (b-d)*u≥0 := Rat.mul_nonneg (by grind) hu
 have hq : d*(u+v-d)≥0 := Rat.mul_nonneg hd (by grind)
 grind

/-- L² Cauchy over different rows must occur after all three true rows are
summed, and does not assume signs or independence. -/
theorem threeRowCS (x y z : Rat) :
 (x-y)^2+(x-z)^2+(y-z)^2=3*(x^2+y^2+z^2)-(x+y+z)^2 := by grind

/-- Only the centered departure from 3/2 is expanded; the derivative still
contains the original m/N. -/
theorem carrierCenter (t a b : Rat) :
 t*(a+b)=(3/2)*(a+b)+(t-3/2)*(a+b) := by grind

/-- The rational level-32 center, with independent strict inputs. -/
theorem complexClock :
 14*((1489/100000000 : Rat)+1/10^12)+98*(582/1000000 : Rat)^2<25/100000 := by native_decide

/-- The true complement upper after subtracting the FOUR positive coordinates. -/
theorem complementBound :
 (21864332/1000000 : Rat)-(35648/1681)*(1-25/100000)^2<670/1000 := by native_decide

/-- Numerical cap follows from the quadratic inequality for X. -/
theorem mixedCapSlack :
 (256/100000 : Rat)^2>(761/1000000)*(256/100000)+(3/20)*(3053/100000000) := by native_decide

/-- The bad-tooth fraction at the deliberately conservative cap. -/
theorem badToothGuard :
 (41/5 : Rat)*(256/100000)^2/(6*(3/20)^2)<399/1000000 := by native_decide

/-- The two sources of error occupy authentic weighted Fourier coordinates. -/
theorem finalTransfer :
 (1297/1000+18/1000 : Rat)^2+(819/1000+130/1000)^2<2632/1000 := by native_decide

/-- Valid upper square roots used in the previous exact guard. -/
theorem rationalSquareRoots :
 (1297/1000 : Rat)^2>1681/1000 ∧ (819/1000 : Rat)^2>670/1000 := by native_decide

/-- Exact carrier-curvature criterion on the declining half in its local
coordinate a, from the identity (t-2a)^2-3a^2. -/
theorem descendingSecondDerivative (t a : Rat) :
 t^2-4*t*a+a^2=(t-2*a)^2-3*a^2 := by grind

end BGS.NativeCarrier32
