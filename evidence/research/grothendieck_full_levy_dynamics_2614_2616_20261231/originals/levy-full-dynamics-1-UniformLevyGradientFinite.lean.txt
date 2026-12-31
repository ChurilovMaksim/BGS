import Lean

/-! Bounded real/rational algebra for the exact audited source f926f59d…
The Herglotz mean, PV tail, Markov semigroup variance, characteristic
integration and stationary-process weak limits are mathematical proofs,
not formalized by these guards. -/
namespace Bgs.UniformLevyGradientFinite

theorem halfThreshold (s b L : Rat) :
    2*(s+L*b)-(s+2*L*b+L*L)=s-L*L := by grind

theorem twoPointVariance (p x y : Rat) :
    p*x*x+(1-p)*y*y-(p*x+(1-p)*y)^2
      = p*(1-p)*(x-y)^2 := by grind

theorem nestedVariance (p m1 m2 v1 v2 : Rat) :
    p*v1+(1-p)*v2-(p*m1+(1-p)*m2)^2
      = p*(v1-m1*m1)+(1-p)*(v2-m2*m2)+p*(1-p)*(m1-m2)^2 := by grind

theorem entropyCharacteristic (h z d : Rat) (hh : h ≠ 0) (hz : h+z ≠ 0) :
    d*d/2*(1/h-1/(h+z)) = d*d*z/(2*h*(h+z)) := by grind

#print axioms halfThreshold
#print axioms twoPointVariance
#print axioms nestedVariance
#print axioms entropyCharacteristic
end Bgs.UniformLevyGradientFinite
