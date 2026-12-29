import Std
/-! Exact two-colour local collision counts, cone algebra and positive freezing.
No full fixed-operator or asymptotic theorem is asserted by these kernels. -/
namespace Bgs.NativeRadicalFreeSignedSymbol

/-- All four orientation pairs occur, not just opposing shores. -/
theorem occurrence_expansion (a b c d : Nat) :
  (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind only

theorem same_shore_is_extra (a b c d : Nat) :
  a*d+b*c ≤ (a+b)*(c+d) := by
  rw [occurrence_expansion]; omega

/-- For disjoint quotient blocks every genuine same-class edge stays local. -/
theorem same_class_implies_same_block {α β γ : Type} (charge : α → β)
  (orbitOnQuotient : β → γ) (x y : α) (h : charge x=charge y) :
    orbitOnQuotient (charge x)=orbitOnQuotient (charge y) := by rw [h]

theorem quotient_component_order (m k N d : Nat) (hd : d≤m) (hk:k≤N*N) :
  d*k≤m*(N*N) := Nat.mul_le_mul hd hk

/-- x*q*rho=q²(1+rho)² clears the radius minimizer p=q*rho. -/
theorem frozen_radius (p q rho x : Rat) (h : p=q*rho)
  (hx : x*rho=q*(1+rho)^2) : p*x=(q+p)^2 := by
  calc _ = q*(x*rho) := by rw [h]; grind only
       _ = _ := by rw [hx,h]; grind only

theorem angular_end_difference (p q y : Rat) :
  2*q+p-(p-2*p*y^2+2*(q+p)*y)=2*(1-y)*(q-p*y) := by grind only

theorem ratio_barrier_identity (n a t u : Rat)
  (h : a=(n+1)*(2+t+u)) :
    a-2*n-1-n*t=(n+1)*u+1+t := by grind only

theorem split_threshold (m r : Nat) (h:r≤m) : r*r≤m*m := Nat.mul_le_mul h h

theorem signed_missing (hard other full : Int) (h:hard+other=full) :
  hard-full= -other := by omega

theorem sign_stability (z approx err : Int) (h: -err≤z-approx) (h2:err<approx) :
  0<z := by omega

#print axioms occurrence_expansion
#print axioms same_shore_is_extra
#print axioms same_class_implies_same_block
#print axioms quotient_component_order
#print axioms frozen_radius
#print axioms angular_end_difference
#print axioms ratio_barrier_identity
#print axioms split_threshold
#print axioms signed_missing
#print axioms sign_stability
end Bgs.NativeRadicalFreeSignedSymbol
