import Lean

/-! Finite algebra used in the original-pulse realized quadratic variation:
    discrete signed-lag occupancy, Gaussian fourth-moment cycle accounting,
    finite Jensen lower bound, and the sharp equal-cluster scale.
    No stochastic convergence, trace bound, or Sine₂ assertion is formalized. -/
namespace Bgs.NativePulseBrownianVariationFinite

/-- The nonnegative-lag window count; negative lag uses the two windows in reverse. -/
def lagCount (s t k : Nat) : Nat :=
  ((List.range s).filter (fun u => decide (u + k < t))).length

theorem lagWindow (s t k : Nat) : lagCount s t k = min s (t-k) := by
  induction s with
  | zero => simp [lagCount]
  | succ s ih =>
    unfold lagCount at *
    rw [List.range_succ, List.filter_append, List.length_append, ih]
    by_cases h : s + k < t
    · simp [h]; omega
    · simp [h]; omega

/-- Complex Gaussian: two bridged 2-cycles, four grouped 4-cycles, two alternating 4-cycles. -/
def wickSquareCov (over grouped alternating : Rat) : Rat :=
  2*over^2 + 4*grouped + 2*alternating

theorem wickLower (x a b : Rat) (ha : 0 ≤ a) (hb : 0 ≤ b) :
  2*x^2 ≤ wickSquareCov x a b := by unfold wickSquareCov; grind

theorem commutingClockCov (u l : Rat) (hl : l ≠ 0) :
  wickSquareCov (u/l) (u/l^2) (u/l^2) * l^2 = 2*u^2+6*u := by
  unfold wickSquareCov; grind

def countQ : List Rat → Rat
 | [] => 0
 | _ :: xs => 1+countQ xs

def valSum : List Rat → Rat
 | [] => 0
 | x :: xs => x+valSum xs

def sqSum : List Rat → Rat
 | [] => 0
 | x :: xs => x*x+sqSum xs

def centeredSq (c : Rat) : List Rat → Rat
 | [] => 0
 | x :: xs => (x-c)*(x-c)+centeredSq c xs

theorem centering (xs : List Rat) (c : Rat) :
 centeredSq c xs = sqSum xs - 2*c*valSum xs + countQ xs*c*c := by
 induction xs with
 | nil => simp [centeredSq,valSum,countQ,sqSum]; grind
 | cons x xs ih => simp only [centeredSq,valSum,countQ,sqSum,ih]; grind

theorem centeredNonneg (xs : List Rat) (c : Rat) : 0 ≤ centeredSq c xs := by
 induction xs with
 | nil => simp [centeredSq]
 | cons x xs ih =>
    simp only [centeredSq]
    have hp : (0 : Rat) ≤ (x-c)^2 := Lean.Grind.OrderedRing.sq_nonneg
    grind

/-- Finite Jensen step in the critical comparator for every list of Gram overlaps. -/
theorem empiricalJensen (xs : List Rat) (c : Rat) (hc : valSum xs = countQ xs*c) :
 countQ xs*c*c ≤ sqSum xs := by
 have h := centeredNonneg xs c
 rw [centering, hc] at h
 grind

theorem withinGroupCardinality (groups labels : Nat) :
 groups * (groups*labels^2) = (groups*labels)^2 := by grind

end Bgs.NativePulseBrownianVariationFinite
