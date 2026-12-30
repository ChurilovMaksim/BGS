import Lean

/-! Finite algebra supporting the Cayley readout; no Montel, ergodicity,
    Blaschke uniqueness, or asymptotic BGS law is formalized here. -/
namespace AnalyticPhysicalMixturePinFinite

theorem cayley_square_delta (u v c : Nat) :
  u*u+(v+2*c)*(v+2*c) = u*u+v*v + 4*(c*v+c*c) := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_assoc]
  rw [show v * (2*c) = 2*(c*v) by ac_rfl]
  rw [show c * (2*c) = 2*(c*c) by ac_rfl]
  omega

theorem cayley_modulus_smaller (u v c : Nat) (hc : 0<c) :
  u*u+v*v < u*u+(v+2*c)*(v+2*c) := by
  rw [cayley_square_delta]
  have h : 0<c*c := Nat.mul_pos hc hc
  omega

theorem parameter_support_mass_split (total left right : Nat) (h : total=left+right) :
  left ≤ total ∧ right ≤ total := by omega

theorem disjoint_probe_strip (c a b : Nat) (h : c<a) (h' : c<b) :
  c < min a b := by omega

#print axioms cayley_square_delta
#print axioms cayley_modulus_smaller
#print axioms parameter_support_mass_split
#print axioms disjoint_probe_strip
end AnalyticPhysicalMixturePinFinite
