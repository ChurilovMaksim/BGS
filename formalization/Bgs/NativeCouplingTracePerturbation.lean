import Bgs.Mathlib.FlatPerturb

/-! The finite operator-to-trace transfer used in the varying-coupling
nonuniformity theorem. The native kick bound and bare tower value are
separate analytic and arithmetic inputs. -/
set_option autoImplicit false
open Matrix
open scoped Matrix.Norms.L2Operator

namespace Bgs.NativeCouplingTracePerturbation

theorem unitary_trace_power_sub_le {n : Type*} [Fintype n] [DecidableEq n]
    (U M : Matrix n n ℂ) (hU : Uᴴ * U = 1) (hM : Mᴴ * M = 1) (q : ℕ) :
    ‖(U ^ q).trace - (M ^ q).trace‖ ≤
      (Fintype.card n : ℝ) * ((q : ℝ) * ‖U - M‖) := by
  rw [← trace_sub]
  exact (Bgs.Mathlib.trace_norm_le_l2 (U ^ q - M ^ q)).trans
    (mul_le_mul_of_nonneg_left
      (Bgs.Mathlib.pow_sub_pow_norm_le
        (Bgs.Mathlib.l2_norm_le_one_of_unitary hU)
        (Bgs.Mathlib.l2_norm_le_one_of_unitary hM) q)
      (Nat.cast_nonneg _))

#print axioms unitary_trace_power_sub_le
end Bgs.NativeCouplingTracePerturbation
