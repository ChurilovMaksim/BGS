import Std
/-! Finite arc-cover and polynomial clock algebra. No Weyl estimate,
semiclassical statement, or asymptotic spectral limit is formalized. -/
namespace Bgs.NativePolynomialClockJointSpectralFinite

theorem cover_pair_count (q : Nat) (hq : 1 ≤ q) :
    q * (q+1) ≤ q * (2*q) := by
  apply Nat.mul_le_mul_left
  omega

theorem cover_count_with_horizon (q a : Nat) (hq : 1 ≤ q) :
    a * (q * (q+1)) ≤ a * (q * (2*q)) :=
  Nat.mul_le_mul_left a (cover_pair_count q hq)

theorem difference_bound (m : Nat) (h u : Int)
    (hh1 : -(m : Int) ≤ h) (hh2 : h ≤ m)
    (hu1 : -(m : Int) ≤ u) (hu2 : u ≤ m) :
    -(2*(m : Int)) ≤ h-u ∧ h-u ≤ 2*(m : Int) := by omega

theorem joint_linear_time (a b x y : Int) :
    (a+b)*x+(a-b)*y = a*x+b*x+(a*y-b*y) := by
  simp [Int.add_mul, Int.sub_mul, Int.add_assoc]

theorem dependent_clock (a : Int) : 2*a-(2*a)=0 := by omega

theorem zero_mod_large_leading (p d q : Nat) : (p*d*q)%p=0 := by
  rw [Nat.mul_assoc, Nat.mul_comm p]
  simp

end Bgs.NativePolynomialClockJointSpectralFinite
#print axioms Bgs.NativePolynomialClockJointSpectralFinite.cover_pair_count
#print axioms Bgs.NativePolynomialClockJointSpectralFinite.cover_count_with_horizon
#print axioms Bgs.NativePolynomialClockJointSpectralFinite.difference_bound
#print axioms Bgs.NativePolynomialClockJointSpectralFinite.joint_linear_time
#print axioms Bgs.NativePolynomialClockJointSpectralFinite.dependent_clock
#print axioms Bgs.NativePolynomialClockJointSpectralFinite.zero_mod_large_leading
