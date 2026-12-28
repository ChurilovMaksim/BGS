import Std

namespace Bgs.NativeNearPeripheralPartialSwapFinite

-- Integer-cleared finite arithmetic guards, not the analytic transfer theorem.
def a : Nat := 41
def b : Nat := 1681
def N : Nat := a*b
def den : Nat := N*N-1
def ca : Nat := a*(b*b-1)
def cb : Nat := b*(a*a-1)

theorem exact_gram_rows_fixture :
  a*(ca*N+cb) = N*den ∧ b*(cb*N+ca) = N*den := by decide

theorem exact_complement_fixture :
  den - (b*b-1) - (a*a-1) = (a*a-1)*(b*b-1) := by decide

theorem projection_margin_fixture :
  (41*41-1)^2 * den ≤ 41^4 * (a*a-1)*(b*b-1) ∧
  (a*a-1)*(b*b-1) ≤ den := by decide

theorem local_triangle_price_fixture :
  (4-2*1)^2 = 4 := by decide

theorem mass_measure_threshold_fixture :
  (1:Nat)^2 * 4 = 2^2 := by decide

end Bgs.NativeNearPeripheralPartialSwapFinite
