import Std

/-! Finite algebraic guards; no chart, integral, or orbit is formalized here. -/

def slideSum (start : Int) : List Int → Int
  | [] => 0
  | next :: rest => (next - start) + slideSum next rest

theorem slideTelescope (start : Int) (nexts : List Int) :
    slideSum start nexts = nexts.foldl (fun _ x => x) start - start := by
  induction nexts generalizing start with
  | nil => simp [slideSum]
  | cons next rest ih =>
    simp only [slideSum, List.foldl_cons, ih]
    omega

theorem plateauOnce (start : Int) (nexts : List Int) (h0 : start = 0)
    (h1 : nexts.foldl (fun _ x => x) start = 1) : slideSum start nexts = 1 := by
  rw [slideTelescope, h1, h0]
  decide

theorem inversePositiveGapBranchIsNegative (u v : Int) (hv : 0 < v) (hu : v < u) :
    v - u < 0 ∧ (0-u) - (v-u) < 0 := by omega

theorem canonicalFourthTimingCleared :
    (2 : Nat) * 46117 * 4200000 = 46117 * 2500 * 3360 := by decide

theorem canonicalBandPowersCleared :
    (3 : Int)*200 - 4*98 = 208 ∧ 200 + 2*(4 - 2*64) = -48 ∧
      8 - 49 = -41 ∧ 8 - 200 = -192 := by decide
