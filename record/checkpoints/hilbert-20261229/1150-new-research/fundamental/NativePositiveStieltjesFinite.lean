import Lean

/-! Finite algebra of the resolvent reparametrization, signed spherical decoder
    and first two coefficients of its second moment. Not the probability theorem. -/
namespace Bgs.NativePositiveStieltjesFinite

theorem resolventChange (q v s : Rat) (h : q+q*v=1) :
  q*(1+s*v)=1-(1-s)*(1-q) := by grind

theorem momentsTriangular (q : Rat) :
  q*(1-q)^3=q-3*q^2+3*q^3-q^4 := by grind

theorem sphereOneGamma (v : Rat) :
  36*(1-v+2*v^2/4-6*v^3/36)=36-36*v+18*v^2-6*v^3 := by grind

theorem sphereTwoGamma (v : Rat) :
  144*(1-(2*v)/2+(6*v^2)/12-(24*v^3)/144)=144-144*v+72*v^2-24*v^3 := by grind

theorem secondMomentCoefficient (r a b : Rat) (ha : r*a=1) (hb : r*(r+1)*b=1) :
  (r*(r+1))*(a^2+b)=2+a := by
  have t1 : r*(r+1)*a^2 = (r*a)*((r*a)+a) := by grind
  have t2 : r*(r+1)*(a^2+b) = r*(r+1)*a^2+r*(r+1)*b := by grind
  rw [t2,t1,ha,hb]; grind

theorem conditionalGain (h k : Rat) : (h+k)^2-h^2-2*h*k=k^2 := by grind

end Bgs.NativePositiveStieltjesFinite
