import Std
import Init.Omega

/-! Arithmetic guards for the occupancy decomposition and birthday cost.
These statements do not formalize Gaussian comparison or the physical mixing input. -/
namespace Bgs.NativePositionBlockGuard

def squareSum : List Nat → Nat
  | [] => 0
  | j :: js => j * j + squareSum js

theorem squareSum_le (js : List Nat) : squareSum js ≤ js.sum * js.sum := by
  induction js with
  | nil => simp [squareSum]
  | cons j js ih =>
    simp only [squareSum, List.sum_cons, Nat.add_mul, Nat.mul_add]
    omega

theorem block_decomposition (m L : Nat) (_hL : 0 < L) (hR : 0 < m / L) :
    (m / L - 1) * L + (L + m % L) = m := by
  have he : (m / L - 1) + 1 = m / L := by omega
  calc
    (m / L - 1) * L + (L + m % L) =
      ((m / L - 1) + 1) * L + m % L := by
        simp [Nat.add_mul, Nat.add_assoc]
    _ = m := by rw [he]; simpa [Nat.mul_comm, Nat.add_comm] using Nat.mod_add_div m L

theorem within_equal_occupation (E B cap : Int)
    (hE : 0 ≤ E) (hC : E ≤ cap) : -B ≤ E-B ∧ E-B ≤ -B+cap := by omega

theorem internal_exponential_threshold :
    1 * 20000 > 17500 := by decide

end Bgs.NativePositionBlockGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativePositionBlockGuard.squareSum_le
#print axioms Bgs.NativePositionBlockGuard.block_decomposition
#print axioms Bgs.NativePositionBlockGuard.within_equal_occupation
#print axioms Bgs.NativePositionBlockGuard.internal_exponential_threshold
