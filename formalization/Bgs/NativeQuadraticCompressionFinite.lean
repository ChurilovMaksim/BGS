import Std
import Std.Tactic

/-! Scoped arithmetic for quadratic leakage-product estimates and fixed-rank
spectral gap sums. Not a matrix compression or native analytic gap formalization. -/
namespace Bgs.NativeQuadraticCompressionFinite

theorem quadraticLeakBudget (a b e : Nat) (ha : a ≤ e) (hb : b ≤ e) : a*b ≤ e*e :=
  Nat.mul_le_mul ha hb

theorem quadraticWordStep (m e c : Nat) (hc : c ≤ m*e) : c*e ≤ m*(e*e) := by
  calc
    c*e ≤ (m*e)*e := Nat.mul_le_mul_right e hc
    _ = m*(e*e) := by rw [Nat.mul_assoc]

theorem rankGapBound (w d top g : Int) (hd : 0 ≤ d)
    (hw : w ≤ d*top) (hg : top ≤ d*g) : w ≤ d*d*g := by
  calc
    w ≤ d*top := hw
    _ ≤ d*(d*g) := Int.mul_le_mul_of_nonneg_left hg hd
    _ = d*d*g := by rw [Int.mul_assoc]

theorem inverseTorus (a b : Int) :
    (3*(3*a-4*b)+4*(-2*a+3*b), 2*(3*a-4*b)+3*(-2*a+3*b)) = (a,b) := by
  congr 1 <;> omega

#print axioms quadraticLeakBudget
#print axioms quadraticWordStep
#print axioms rankGapBound
#print axioms inverseTorus
end Bgs.NativeQuadraticCompressionFinite
