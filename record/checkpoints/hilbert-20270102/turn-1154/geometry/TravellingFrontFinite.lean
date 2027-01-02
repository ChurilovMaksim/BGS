import Lean

/-! Discrete laws of the two-sided moving threshold; not the native transfer proof. -/
namespace Bgs.TravellingFront

def wedge (p n : Int) : Int := max 0 (p-n+1)
theorem wedgeSecond (p n : Int) :
    wedge p n - 2*wedge p (n+1)+wedge p (n+2) = if p=n then 1 else 0 := by
  simp only [wedge,Int.max_def]
  split <;> split <;> split <;> split <;> omega

theorem normalTransport (m l j : Int) : 2*(l+j)-(m+2*j)=2*l-m := by omega
theorem admissibleWedge (k m l r s d : Int) :
    (l≤k+r ∧ l≤m-k+s-d) ↔ (l-r≤k ∧ k≤m+s-d-l) := by omega
theorem countLength (m l r s d : Int) :
    m+s-d-l-(l-r)+1 = r+s-d-(2*l-m)+1 := by omega

/-- Two flags at one offset must count exactly once; only different-offset pairs
pay the Boolean degree-two correction. -/
theorem twoFlagOffset (a b : Nat) :
    (if a=b then (1:Int) else 2) - (if a=b then 0 else 1) = 1 := by
  by_cases h : a=b <;> simp [h]

theorem longArcExcess (u v m A q : Int) (hu : m-2*q≤2*u) (hv:m-2*q≤2*v)
    (hin:u+v≤m+A) : 2*u≤m+2*(A+q) ∧ 2*v≤m+2*(A+q) := by omega

/-- If two possible components together cover 2D edges, one reaches D. -/
theorem componentGuard (a b D : Nat) (h:2*D≤a+b) : D≤a ∨ D≤b := by omega

/-- Uniform exponents after choosing a fixed collar exponent and only then
the admissible fixed fraction of slip: u=AS, v=A log(1/Δ). -/
theorem exponentialBudget (u v gap collar : Int) (hu:4*u≤gap) (hv:4*v≤gap)
    (hc:4*u≤collar) (hn:0≤collar) :
    2*(u+v-gap)≤-gap ∧ 2*(u-collar)≤-collar := by omega

/-- The area-cover exponent is 2θ−1; literal Hölder θ=.98 gives .96. -/
theorem collarExponent (L : Int) : 2*(98*L)-100*L=96*L := by omega

#print axioms wedgeSecond
#print axioms normalTransport
#print axioms admissibleWedge
#print axioms countLength
#print axioms twoFlagOffset
#print axioms longArcExcess
#print axioms componentGuard
#print axioms exponentialBudget
#print axioms collarExponent
end Bgs.TravellingFront
