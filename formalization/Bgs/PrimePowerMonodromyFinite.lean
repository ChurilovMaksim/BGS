import Mathlib

/- Narrow finite algebra/arithmetic guards for the Bloch block-monodromy proof.
   This does NOT formalize compact Lie subgroups, holonomies, or coverings.
   Draft, not compiled in this executor. -/

namespace Bgs

/-- For B = ((3,2),(4,3)), a B-invariant integer-lattice map kills
both generators of 2 Z².  The codomain models the abelian monodromy image. -/
theorem native_dual_monodromy_kills_even
    {A : Type*} [AddCommGroup A] (f : (ℤ × ℤ) →+ A)
    (h1 : f (3, 4) = f (1, 0))
    (h2 : f (2, 3) = f (0, 1)) :
    f (2, 0) = 0 ∧ f (0, 2) = 0 := by
  have v1 : f (2, 4) = 0 := by
    have e : ((2, 4) : ℤ × ℤ) = (3, 4) - (1, 0) := by
      ext <;> norm_num
    rw [e, map_sub, h1, sub_self]
  have v2 : f (2, 2) = 0 := by
    have e : ((2, 2) : ℤ × ℤ) = (2, 3) - (0, 1) := by
      ext <;> norm_num
    rw [e, map_sub, h2, sub_self]
  constructor
  · have e : ((2, 0) : ℤ × ℤ) = (2, 2) + (2, 2) - (2, 4) := by
      ext <;> norm_num
    rw [e, map_sub, map_add, v1, v2]
    simp
  · have e : ((0, 2) : ℤ × ℤ) = (2, 4) - (2, 2) := by
      ext <;> norm_num
    rw [e, map_sub, v1, v2]
    simp

/-- A positive transitive sheet count dividing both 4 and 41^n is one. -/
theorem native_prime_power_sheet_count (n b : ℕ)
    (hb : 0 < b) (h4 : b ∣ 4) (hN : b ∣ 41 ^ n) : b = 1 := by
  have hc : Nat.Coprime (41 ^ n) 4 :=
    (show Nat.Coprime 41 4 by decide).pow_left n
  have hg : b ∣ Nat.gcd (41 ^ n) 4 :=
    Nat.dvd_gcd hN h4
  rw [hc.gcd_eq_one] at hg
  exact Nat.dvd_one.mp hg

/-- The arithmetic source of the order-four monodromy quotient. -/
theorem native_dual_monodromy_det :
    ((3 : ℤ) - 1) * (3 - 1) - 2 * 4 = -4 := by
  norm_num

#print axioms native_dual_monodromy_kills_even
#print axioms native_prime_power_sheet_count
#print axioms native_dual_monodromy_det

end Bgs

