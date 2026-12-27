import Std
namespace Bgs.MultirankPinFinite

-- A finite transparent algebra kernel, not the analytic point-process proof.
def volumeNumerator (r : Nat) : Nat := 2 ^ r
def coneNumerator (r : Nat) : Nat := 2 ^ (r+1)
theorem cone_doubles_ball (r : Nat) :
    coneNumerator r = 2 * volumeNumerator r := by
  simp [coneNumerator, volumeNumerator, Nat.pow_succ, Nat.mul_comm]

-- Two-rank ball: weighted L1 radius a/2 after denominator clearing.
theorem weighted_rank_bound (a k l u v : Nat)
    (h : 2 * (k*u + l*v) <= a) : 2*(k*u) <= a ∧ 2*(l*v) <= a := by
  omega

-- Denominator-cleared beta identities on finite natural arguments.
theorem finite_beta_examples :
    ((2 : Nat)*3 + 1*2 = 2*1*3 + 2) ∧
    ((3 : Nat)*4 + 2*3 = 2*2*4 + 2) ∧
    ((4 : Nat)*5 + 3*4 = 2*3*5 + 2) := by decide

end Bgs.MultirankPinFinite
