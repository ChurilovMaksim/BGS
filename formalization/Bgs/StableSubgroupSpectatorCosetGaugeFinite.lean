import Std
/-! Scoped finite subgroup spectral re-centering and low-coset quadratic identities.
Not a formalization of native semiclassical support or Gaussian law. -/
namespace Bgs.StableSubgroupSpectatorCosetGaugeFinite

theorem subgroupRecenter (c b a K k : Int) (h : c-b=a+K*k) :
    c-a=b+K*k ∧ c-(c-a)=a := by omega

/-- Low-coordinate bridge residues are unchanged by high multiples. -/
theorem compatibleRecurrence (y0 y1 y2 z0 z1 z2 h : Int) :
    ((y2+h*z2)-6*(y1+h*z1)+(y0+h*z0))-(y2-6*y1+y0)=h*(z2-6*z1+z0) := by grind

/-- Exact adjacent and on-site phase expansions in the low coset. -/
theorem adjacentExpansion (x y z w h : Int) :
    (x+h*z)*(y+h*w)-x*y=h*(x*w+y*z)+h*h*z*w := by grind

theorem onsiteExpansion (x z h : Int) :
    (x+h*z)*(x+h*z)-x*x=2*h*x*z+h*h*z*z := by grind

/-- The gcd divisor factors out of every polynomial term. -/
theorem supportDivisibility (g h a r b z q : Int) (hh : h=g*r) (ha : a=g*b) :
    a*z+h*q=g*(b*z+r*q) := by rw [hh,ha]; grind

/-- Dividing the endpoint difference by h retains congruences mod K. -/
theorem compatibleDivision (h K z w k : Int) (hc : z-w=K*k) :
    h*z-h*w=(h*K)*k := by grind

/-- Nonzero subgroup harmonic index has at least three odd cosets. -/
theorem oddHarmonicGap (K g i : Nat) (h : K=g*i) (ho : K%2=1) (hi : 2≤i) :
    3*g≤K := by
  by_cases h3 : 3≤i
  · calc 3*g = g*3 := Nat.mul_comm _ _
         _ ≤ g*i := Nat.mul_le_mul_left g h3
         _ = K := h.symm
  · have hi2 : i=2 := by omega
    subst i
    omega

end Bgs.StableSubgroupSpectatorCosetGaugeFinite
#print axioms Bgs.StableSubgroupSpectatorCosetGaugeFinite.subgroupRecenter
#print axioms Bgs.StableSubgroupSpectatorCosetGaugeFinite.compatibleRecurrence
#print axioms Bgs.StableSubgroupSpectatorCosetGaugeFinite.adjacentExpansion
#print axioms Bgs.StableSubgroupSpectatorCosetGaugeFinite.onsiteExpansion
#print axioms Bgs.StableSubgroupSpectatorCosetGaugeFinite.supportDivisibility
#print axioms Bgs.StableSubgroupSpectatorCosetGaugeFinite.compatibleDivision
#print axioms Bgs.StableSubgroupSpectatorCosetGaugeFinite.oddHarmonicGap
