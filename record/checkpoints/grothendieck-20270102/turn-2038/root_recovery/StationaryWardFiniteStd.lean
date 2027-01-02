import Std
namespace StationaryWardFiniteStd

theorem one_step_decomposition (c cr b r chi : Rat)
    (hr : c * (1 - chi) * r = (cr - c) * b * r) :
    c * r = c * chi * r + cr * b * r - c * b * r := by
  grind

theorem artificial_order (lambda a p : Rat) (J : Nat) :
    lambda * (lambda ^ J * a) * p = lambda ^ (J + 1) * (a * p) := by
  rw [Rat.pow_succ]
  grind

#print axioms one_step_decomposition
#print axioms artificial_order
end StationaryWardFiniteStd
