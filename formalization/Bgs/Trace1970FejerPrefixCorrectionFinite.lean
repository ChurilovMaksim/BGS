import Std

/-! Finite algebra for the TRACE-1970 positive-prefix Fejer correction.
This formalizes the arithmetic conversion from a bounded triangular
charge to a bounded central half-block of nonnegative coefficients.
It does NOT formalize Fourier positivity of a measure, continuous Fejer
localization, the native return estimate, or an asymptotic Abel criterion.
All quantities are scaled by the triangular width to remain integral. -/

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

namespace Bgs.Trace1970FejerPrefixCorrectionFinite

def rawMass : List (Nat × Nat) → Nat
  | [] => 0
  | (_, t) :: xs => t + rawMass xs

/-- Each row gives the unsigned distance from the center and its coefficient. -/
def triangularCharge (m : Nat) : List (Nat × Nat) → Nat
  | [] => 0
  | (j, t) :: xs => (m - j) * t + triangularCharge m xs

theorem halfBandWeight (m j : Nat) (hj : 2*j ≤ m) :
    m ≤ 2*(m-j) := by omega

theorem rawHalfBandBound (m : Nat) (xs : List (Nat × Nat))
    (hx : ∀ row ∈ xs, 2*row.1 ≤ m) :
    m * rawMass xs ≤ 2 * triangularCharge m xs := by
  induction xs with
  | nil => simp [rawMass, triangularCharge]
  | cons x xs ih =>
      rcases x with ⟨j,t⟩
      have hh := halfBandWeight m j (hx (j,t) (by simp))
      have ht : m*t ≤ 2*((m-j)*t) := by
        simpa [Nat.mul_assoc] using Nat.mul_le_mul_right t hh
      have htail := ih (fun row hr => hx row (by simp [hr]))
      simp only [rawMass, triangularCharge, Nat.mul_add]
      exact Nat.add_le_add ht htail

/-- A triangular coefficient sum is bounded by the raw prefix sum
times its width (before applying Fourier-theoretic central domination). -/
theorem triangularLeRaw (m : Nat) (xs : List (Nat × Nat)) :
    triangularCharge m xs ≤ m * rawMass xs := by
  induction xs with
  | nil => simp [rawMass, triangularCharge]
  | cons x xs ih =>
      rcases x with ⟨j,t⟩
      have hh : (m-j)*t ≤ m*t :=
        Nat.mul_le_mul_right t (Nat.sub_le m j)
      simp only [rawMass, triangularCharge, Nat.mul_add]
      exact Nat.add_le_add hh ih

/-- Discarding nonnegative coefficients cannot increase their charge. -/
theorem triangularFilterLe (m : Nat) (pred : Nat × Nat → Bool)
    (xs : List (Nat × Nat)) :
    triangularCharge m (xs.filter pred) ≤ triangularCharge m xs := by
  induction xs with
  | nil => simp [triangularCharge]
  | cons x xs ih =>
      rcases x with ⟨j,t⟩
      by_cases h : pred (j,t) = true
      · simpa [List.filter_cons,h,triangularCharge] using
          Nat.add_le_add_left ih ((m-j)*t)
      · have hb : triangularCharge m (xs.filter pred) ≤
          (m-j)*t + triangularCharge m xs := by omega
        simpa [List.filter_cons,h,triangularCharge] using hb

/-- If the entire shifted triangular charge is at most the normalized
central budget, then every integer half-band has raw mass at most
twice the corresponding budget after undoing the width scaling. -/
theorem shiftedHalfBlockBound (m budget : Nat) (xs : List (Nat × Nat))
    (hc : triangularCharge m xs ≤ budget) :
    m * rawMass (xs.filter fun row => decide (2*row.1 ≤ m)) ≤ 2*budget := by
  let pred : Nat × Nat → Bool := fun row => decide (2*row.1 ≤ m)
  have hsel : ∀ row ∈ xs.filter pred, 2*row.1 ≤ m := by
    intro row hr
    have h := (List.mem_filter.mp hr).2
    simpa [pred] using h
  have h1 := rawHalfBandBound m (xs.filter pred) hsel
  have h2 := Nat.le_trans (triangularFilterLe m pred xs) hc
  exact Nat.le_trans h1 (Nat.mul_le_mul_left 2 h2)

def cycleReturn (n h : Nat) : Nat := if h % n = 0 then n else 0

/-- A zero finite prefix does not exclude order-N single distant spikes. -/
theorem lateSpikeControl :
    ((List.range 40).map fun h => cycleReturn 41 (h+1)).sum = 0 ∧
    cycleReturn 41 (41*10000000) = 41 := by decide

end Bgs.Trace1970FejerPrefixCorrectionFinite

#print axioms Bgs.Trace1970FejerPrefixCorrectionFinite.halfBandWeight
#print axioms Bgs.Trace1970FejerPrefixCorrectionFinite.rawHalfBandBound
#print axioms Bgs.Trace1970FejerPrefixCorrectionFinite.triangularLeRaw
#print axioms Bgs.Trace1970FejerPrefixCorrectionFinite.triangularFilterLe
#print axioms Bgs.Trace1970FejerPrefixCorrectionFinite.shiftedHalfBlockBound
#print axioms Bgs.Trace1970FejerPrefixCorrectionFinite.lateSpikeControl
