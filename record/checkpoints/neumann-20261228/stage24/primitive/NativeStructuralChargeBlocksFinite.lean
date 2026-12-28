/- Exact arithmetic parts of rank-loss-controlled structural charge rounding.
The continuous POVM, polar and native semiclassical statements are analytic. -/
import Std
namespace Bgs.NativeStructuralChargeBlocksFinite

theorem traceRankExcess (d m q e : Int)
    (h₁ : 0 ≤ d-m) (h₂ : d-m ≤ e)
    (h₃ : -2*e ≤ q-m) (h₄ : q-m ≤ 2*e) :
    -3*e ≤ q-d ∧ q-d ≤ 3*e := by omega

theorem discardedRank (d q e : Nat) (h : q ≤ d+3*e) :
    q-min q d ≤ 3*e := by omega

theorem retainedRank (d q e : Nat) (h : d ≤ q+3*e) :
    d ≤ min d q + 3*e := by omega

/-- Scalar nearest-indicator cost, cleared denominator. Lower half. -/
theorem roundLower (v n : Nat) (h : 2*v ≤ n) :
    v*n ≤ 2*v*(n-v) := by
  have hn : n ≤ 2*(n-v) := by omega
  calc
    v*n ≤ v*(2*(n-v)) := Nat.mul_le_mul_left v hn
    _ = _ := by grind

/-- Scalar nearest-indicator cost, cleared denominator. Upper half. -/
theorem roundUpper (v n : Nat) (h : n ≤ 2*v) :
    (n-v)*n ≤ 2*v*(n-v) := by
  calc
    (n-v)*n ≤ (n-v)*(2*v) := Nat.mul_le_mul_left _ h
    _ = _ := by grind

theorem nativeDualCharge (a b x y : Int) :
    (3*a+2*b)*(3*x-4*y)+(4*a+3*b)*(-2*x+3*y)=a*x+b*y := by grind

theorem nativeQuadraticInvariant (a b : Int) :
    2*(3*a+2*b)^2-(4*a+3*b)^2=2*a^2-b^2 := by grind

end Bgs.NativeStructuralChargeBlocksFinite
