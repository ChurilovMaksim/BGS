import Std
import Std.Tactic

namespace Bgs.ConditionalOneShoreAperture

theorem amgm_squared (a b : Rat) : 2*a*b≤a*a+b*b := by
  have h : 0≤(a-b)*(a-b) := by
    by_cases h0 : 0≤a-b
    · exact Rat.mul_nonneg h0 h0
    · have h1 : 0≤b-a := by grind
      have h2 := Rat.mul_nonneg h1 h1
      grind
  grind

theorem block_budget (d k r : Nat) (h:r≤k*d) : r+d≤(k+1)*d := by
  rw [Nat.add_mul, Nat.one_mul]
  omega
end Bgs.ConditionalOneShoreAperture
