import Std

/-! Exact outer arithmetic for the pinned raw-pressure-prefix argument.
No formal claim about the pulse geometry, Gibbs comparison, Fourier decay,
or the trace asymptotic is made here. -/

namespace Bgs.NativeRawPrefixGuard

/-- The order here is last nonzero pulse first. -/
def fourDecay : List Int → Prop
  | [] => True
  | a :: xs =>
    0 ≤ a ∧ (match xs with
      | [] => True
      | b :: _ => 4 * b ≤ a) ∧ fourDecay xs

/-- A finite geometric derivative bound, without a limit or rounding. -/
theorem fourDecay_tailSum (a : Int) (xs : List Int) :
    fourDecay (a :: xs) → 3 * xs.sum ≤ a := by
  intro h
  induction xs generalizing a with
  | nil =>
    change 0 ≤ a ∧ True ∧ True at h
    simpa using h.1
  | cons b tail ih =>
    change 0 ≤ a ∧ 4 * b ≤ a ∧ fourDecay (b :: tail) at h
    have hs : 3 * tail.sum ≤ b := ih b h.2.2
    simp only [List.sum_cons]
    omega

/-- The last-pulse lower envelope 9 dominates the earlier upper envelope 11
when the absolute propagated derivative grows by at least 4 per date.
All quantities have been scaled by 10. -/
theorem lastPulseDominates (a leading earlier : Int) (xs : List Int)
    (ha : 0 < a) (h : fourDecay (a :: xs))
    (hl : 9 * a ≤ leading) (he : earlier ≤ 11 * xs.sum) :
    earlier < leading := by
  have hs : 3 * xs.sum ≤ a := fourDecay_tailSum a xs h
  omega

def forward (q p : Int) : Int × Int := (3*q + 4*p, 2*q + 3*p)

def backward (q p : Int) : Int × Int := (3*q - 4*p, -2*q + 3*p)

/-- The integer winding recurrence is exact, in both cat conventions. -/
theorem integralCarry (q p : Int) :
    (forward q p).1 + (backward q p).1 = 6*q ∧
    (forward q p).2 + (backward q p).2 = 6*p := by
  constructor <;> simp [forward, backward] <;> omega

end Bgs.NativeRawPrefixGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.NativeRawPrefixGuard.fourDecay_tailSum
#print axioms Bgs.NativeRawPrefixGuard.lastPulseDominates
#print axioms Bgs.NativeRawPrefixGuard.integralCarry
