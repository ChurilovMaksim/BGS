import Std
/-! Arithmetic kernel for the explicit native signed-profile separation
certificate. The algebraic symmetric polynomial construction, native
nonvanishing and Roy's external estimate are not formalized here. -/
namespace Bgs.NativeEffectiveProfile

theorem square_orbit_bound (N R D : Nat) (hD : D ≤ N^R) :
    D*D ≤ N^(2*R) := by
  calc
    D*D ≤ (N^R)*(N^R) := Nat.mul_le_mul hD hD
    _ = N^(R+R) := (Nat.pow_add N R R).symm
    _ = N^(2*R) := by rw [Nat.two_mul]

theorem cross_factor_degree (N R a p : Nat)
    (ha : a ≤ R) (hp : p ≤ N*R+R) :
    N*a+p ≤ (2*N+1)*R := by
  calc
    N*a+p ≤ N*R+(N*R+R) := Nat.add_le_add (Nat.mul_le_mul_left N ha) hp
    _ = (2*N+1)*R := by
      rw [Nat.add_mul, Nat.mul_assoc, Nat.two_mul, Nat.one_mul]
      omega

theorem cross_total_degree (N R D a p : Nat)
    (hD : D ≤ N^R) (ha : a ≤ R) (hp : p ≤ N*R+R) :
    (N*a+p)*(D*D) ≤ ((2*N+1)*R)*(N^(2*R)) := by
  exact Nat.mul_le_mul (cross_factor_degree N R a p ha hp) (square_orbit_bound N R D hD)

theorem clearing_exponent (d J Q : Nat) (x : Int)
    (hlo : -(Int.ofNat (d*J*Q)) ≤ x)
    (hhi : x ≤ Int.ofNat (d*J*Q)) :
    0 ≤ x+Int.ofNat (d*J*Q) ∧ x+Int.ofNat (d*J*Q) ≤ 2*Int.ofNat (d*J*Q) := by
  omega

end Bgs.NativeEffectiveProfile
#print axioms Bgs.NativeEffectiveProfile.square_orbit_bound
#print axioms Bgs.NativeEffectiveProfile.cross_factor_degree
#print axioms Bgs.NativeEffectiveProfile.cross_total_degree
#print axioms Bgs.NativeEffectiveProfile.clearing_exponent

