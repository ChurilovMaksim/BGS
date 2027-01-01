import Std
namespace Bgs.TriangleOddOrderFinite

-- The exact F5 factor and irreducibility certificates are independently replayed
-- by the finite checker. Here are the elementary order and consistency kernels.
theorem odd_order_divides_odd_part (d a m : Nat) (hc : Nat.Coprime d 2)
    (h : d ∣ 2^a * m) : d ∣ m := by
  exact (Nat.Coprime.pow_right a hc).dvd_of_dvd_mul_left h

theorem removed_two_part_contradiction (d a m : Nat) (hc : Nat.Coprime d 2)
    (h : d ∣ 2^a*m) (hn : ¬ d ∣ m) : False :=
  hn (odd_order_divides_odd_part d a m hc h)

theorem actual_factor_degrees : 176+4+4+6+176+310 = (676 : Nat) := by decide

theorem strict_valuation_margin : (4*3+1 : Nat)<5*3 := by decide

end Bgs.TriangleOddOrderFinite
