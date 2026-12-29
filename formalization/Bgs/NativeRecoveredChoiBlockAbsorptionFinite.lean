import Lean

/-! Newly reconstructed arithmetic of the positive two-block absorption.
These exact rational-scale inequalities use integers; they do not formalize
the infinite packet lift, its positivity, or the Choi theorem. -/
namespace NativeRecoveredChoiBlockAbsorptionFinite

theorem absorb_inner (u v a : Nat) (h : 9*u ≤ 10*a*v + 4*u) :
    5*u ≤ 10*a*v := by omega

theorem absorb_outer (u err bound : Nat) (h : 2*u ≤ bound + err)
    (herr : err ≤ u) : u ≤ bound := by omega

theorem positive_cross_budget (x y : Int) :
    x*x + y*y + (x*y+y*x) = (x+y)*(x+y) := by
  simp [Int.add_mul,Int.mul_add]
  omega

end NativeRecoveredChoiBlockAbsorptionFinite
