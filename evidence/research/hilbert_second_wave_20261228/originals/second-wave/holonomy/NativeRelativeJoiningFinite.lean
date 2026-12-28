import Std

/-! Finite algebraic guards; not a formalization of Gibbs disintegration,
Hopf's argument, Frostman regularity or the quantum packet estimates. -/
namespace Bgs.NativeRelativeJoiningFinite

/-- Two lifts with the same residue retain that residue after a winding shift. -/
theorem projectionWindingShift (x y m : Int) (h : x = y + m) :
    x - m = y := by omega

/-- Substitute a two-coordinate sum to expose the difference of the coefficients. -/
theorem pairConditionedCoefficient (a b x t : Int) :
    a*x+b*(t-x) = (a-b)*x+b*t := by
  rw [Int.mul_sub, Int.sub_mul]
  omega

/-- Grouping two shores of equal sums gives precisely the three differences. -/
theorem twoShoreClockCoefficients (a b c d x y t : Int) :
    a*x+b*(t-x)-c*y-d*(t-y) =
    (a-b)*x+(d-c)*y+(b-d)*t := by
  rw [Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.sub_mul, Int.sub_mul]
  omega

theorem commonDateCoefficient (a b c d : Int)
    (h1 : a-b=0) (h2 : d-c=0) (h3 : b-d=0) :
    a=b ∧ b=c ∧ c=d := by omega

/-- Exact stable/unstable finite factor measure formula's scalar kernel. -/
theorem productMassIdentity (a b c d : Nat) :
    (a*b)*(c*d) = (a*c)*(b*d) := by
  ac_rfl

end Bgs.NativeRelativeJoiningFinite

