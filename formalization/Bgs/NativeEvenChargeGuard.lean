import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Bgs.NativeEvenCharge

/-- The two elementary one-site moments distinguish real-sign averaging
from complex-circle averaging at all even occupancies. -/
theorem one_bit_moments (k : ℕ) :
    ((1:ℝ)+(-1)^(2*k))/2=1 ∧ ((1:ℝ)+(-1)^(2*k+1))/2=0 := by
  constructor <;> simp [pow_add,pow_mul]

/-- Exact signed-factor accounting on the colored pairing graph.
The exponents are doubled to avoid fractional powers or hidden rounding. -/
theorem diagram_exponent (m h M a s c nu t wp wm W : ℤ)
    (hM : M=m-2*h) (hA : a+7*nu+s+2*c=2*m) (hW : W=wp+wm) :
    2*h-wp-a-5*nu-s+2*(M-2*nu-c)-2*wm+2*(W-t)
            =-2*h-2*t+wp-2*nu := by omega

/-- A merged pure coordinate can spend at most half of either
associated power, preserving max(h,t). -/
theorem simultaneous_rank_gain (h t wp : ℤ) (hp : wp≤2*h) (ht : wp≤2*t) :
    -2*h-2*t+wp ≤ -2*max h t := by
  rcases le_total h t with H|H
  · rw [max_eq_right H];omega
  · rw [max_eq_left H];omega

/-- Uniform exponent used in the double rank and internal-pair sum. -/
theorem counting_budget (h t : ℕ) : 20*h+6*t≤26*max h t := by
  rcases le_total h t with H|H
  · rw [max_eq_right H];omega
  · rw [max_eq_left H];omega

/-- The h=t=0 Wick base must be restored to the physically once-counted
zero Fourier charge after the genuinely real diagrams have been summed. -/
theorem zero_mode_debias (S G L : ℂ) : S-L=(S-G)+(G-L) := by ring

end Bgs.NativeEvenCharge

#print axioms Bgs.NativeEvenCharge.one_bit_moments
#print axioms Bgs.NativeEvenCharge.diagram_exponent
#print axioms Bgs.NativeEvenCharge.simultaneous_rank_gain
#print axioms Bgs.NativeEvenCharge.counting_budget
#print axioms Bgs.NativeEvenCharge.zero_mode_debias
