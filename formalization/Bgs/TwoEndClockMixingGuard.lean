import Lean
namespace BGS.TwoEndClockMixing

theorem exitCatProjectedFrequency (a k d u u₀ : Int)
  (ha : a = -k*u) (hd : d=3*u-u₀) : 3*a+d*k=(-k)*u₀ := by grind

theorem plusAndMinusProjection (a k u z : Int) (hz : z=0) :
  (-4*u*k+z = 4*a) ↔ (4*u*k+z = -4*a) := by
  subst z
  constructor <;> intro h <;> grind

theorem reflectedShootingMod (t v n u h : Int) (h₁ : n=v*t+u*h) : n-v*t = u*h := by omega

theorem bareLagOpposite (a u d k : Int) (hs : d*d-8*u*u=1) (hk : k*u=a*(1-d)) :
  (d*k+8*u*a)*u = -k*u := by
  have h : d*(k*u)= d*(a*(1-d)) := congrArg (fun z : Int => d*z) hk
  have q : a*(d*d-8*u*u)=a*1 := congrArg (fun z : Int => a*z) hs
  grind

#print axioms exitCatProjectedFrequency
#print axioms plusAndMinusProjection
#print axioms reflectedShootingMod
#print axioms bareLagOpposite
end BGS.TwoEndClockMixing
