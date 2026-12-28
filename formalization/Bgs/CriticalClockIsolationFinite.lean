import Std

/-! Exact finite arithmetic used in the critical-clock packet. The inequalities,
CUE arithmetic and threshold checks below are kernel-checked; the analytic
frame, Palm-convergence and Paley–Wiener arguments are not encoded here. -/

namespace CriticalClockIsolationFinite

/-- A normalized readout with error < half the target, paired with a witness
of total absolute coefficient mass ≤ L, must leave a sidelobe.  Integers
represent a common positive scale; the imported norm bound is explicit. -/
theorem robust_half_witness (target err sidelobe : Nat)
    (hApprox : 2*err < target) (hRead : target ≤ err+sidelobe) :
    target < 2*sidelobe := by omega

/-- Positive-density divergence criterion at a fixed integer threshold for
a finite, nonnegative sum, in cleared common units. -/
theorem majority_cardinal_cost (n good sumCost q : Nat)
    (hg : n ≤ 2*good) (hc : good*q ≤ sumCost) :
    n*q ≤ 2*sumCost := by
  calc
    n*q ≤ (2*good)*q := Nat.mul_le_mul_right q hg
    _ = 2*(good*q) := Nat.mul_assoc 2 good q
    _ ≤ 2*sumCost := Nat.mul_le_mul_left 2 hc

/-- Sum of integer powers through k−1. -/
def sqsum : Nat → Nat
  | 0 => 0
  | k+1 => sqsum k + k*k

theorem six_sqsum_succ (n : Nat) :
    6*sqsum (n+1) = n*(n+1)*(2*n+1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [sqsum, Nat.mul_add, ih]
    grind

/-- Constant in the signed physical one-step inequality, cleared exactly. -/
theorem literal_gain :
    (48612+49788)*10*159 > (6100*159+24*10)*161 := by decide

/-- The expected reciprocal cost (n²+2)/3 is 1 at n=1, and >1 at n≥2.
This proposition checks only its rational algebra, not the CUE identity. -/
theorem haar_numerator_floor (n : Nat) (hn : 2 ≤ n) : 3 < n*n+2 := by
  have hh : 2*2 ≤ n*n := Nat.mul_le_mul hn hn
  omega

end CriticalClockIsolationFinite
set_option pp.fullNames true
#print axioms CriticalClockIsolationFinite.robust_half_witness
#print axioms CriticalClockIsolationFinite.majority_cardinal_cost
#print axioms CriticalClockIsolationFinite.six_sqsum_succ
#print axioms CriticalClockIsolationFinite.literal_gain
#print axioms CriticalClockIsolationFinite.haar_numerator_floor
