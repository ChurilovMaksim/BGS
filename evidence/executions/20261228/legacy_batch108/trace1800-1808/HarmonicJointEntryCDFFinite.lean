import Std
import Std.Tactic

/-! Scoped integer algebra: product indicator gap and degree choices for
joint entry CDF theorem. Not a formalization of Haar block density,
Laguerre coefficient estimates or native matrix law. -/
namespace Bgs.HarmonicJointEntryCDFFinite

/-- The two-cell product gap identity used in the nonnegative telescope. -/
theorem productGapIdentity (u v i j : Int) :
  u*v-i*j = (u-i)*v+i*(v-j) := by
  simp only [Int.sub_mul, Int.mul_sub]
  omega

/-- Degree allocation K/l with integer floor is legal. -/
theorem degreeAllocation (l K : Nat) : l*(K/l)≤K := by
  have h := Nat.mod_add_div K l
  omega

/-- Exact example gamma=u=1/9, cell delta=1/28 (cleared denominators). -/
theorem exponentExample : 2*4<9 ∧ 23<27 ∧ 3*9<28 := by decide

#print axioms productGapIdentity
#print axioms degreeAllocation
#print axioms exponentExample
end Bgs.HarmonicJointEntryCDFFinite
