import Lean

/-! Algebraic guards for the pinned occupation-profile expansion.
Jacobi's complementary-minor identities and the signed shell expansion
are inputs, not formalized matrix theorems. No analytic limit is used. -/
namespace Bgs.NativePinnedFermionicProfileGuard

variable {R : Type u} [Lean.Grind.CommRing R]

private theorem signSquare (n : Nat) :
    (-1:R)^n * (-1:R)^n = 1 := by
  induction n with
  | zero => rw [Lean.Grind.Semiring.pow_zero]; grind
  | succ n ih =>
    rw [Lean.Grind.Semiring.pow_succ]
    calc
      _ = (-1:R)^n * (-1:R)^n := by grind
      _ = 1 := ih

/-- Kc, Mc are the two complementary minors and dK, dM the two full
determinants. The Jacobi exponents reverse order when swapping shores.
Only preservation of products and the two signs is needed of bar. -/
theorem signedComplement (N r i j : Nat) (hr : r ≤ N)
    (bar : R → R) (hmul : ∀ x y, bar (x*y) = bar x * bar y)
    (h1 : bar 1 = 1) (hm1 : bar (-1) = -1)
    (K M Kc Mc dK dM : R)
    (hK : Kc = (-1:R)^(i+j) * dK * bar K)
    (hM : Mc = (-1:R)^(j+i) * dM * bar M) :
    (-1:R)^(N-r) * Kc * Mc =
      ((-1:R)^N * (dK*dM)) * bar ((-1:R)^r * K * M) := by
  have hb (m : Nat) : bar ((-1:R)^m) = (-1:R)^m := by
    induction m with
    | zero => rw [Lean.Grind.Semiring.pow_zero, h1]
    | succ m ih => rw [Lean.Grind.Semiring.pow_succ, hmul, ih, hm1]
  have hsign : (-1:R)^N * (-1:R)^r = (-1:R)^(N-r) := by
    calc
      _ = ((-1:R)^(N-r) * (-1:R)^r) * (-1:R)^r := by
        rw [← Lean.Grind.Semiring.pow_add (-1:R) (N-r) r, Nat.sub_add_cancel hr]
      _ = _ := by rw [Lean.Grind.Semiring.mul_assoc, signSquare]; grind
  rw [hK, hM, Nat.add_comm j i, hmul, hmul, hb]
  calc
    _ = ((-1:R)^(i+j) * (-1:R)^(i+j)) *
        (((-1:R)^N * (-1:R)^r) * (dK*dM) * (bar K * bar M)) := by
      rw [hsign]
      grind
    _ = _ := by rw [signSquare]; grind

def centered (N r cap n : Nat) : Rat := (n:Rat) - (r:Rat)*cap/N

private theorem castSub (a b : Nat) (hb : b ≤ a) :
    ((a-b:Nat):Rat) = (a:Rat)-b := by
  have h := Rat.natCast_add (a-b) b
  rw [Nat.sub_add_cancel hb] at h
  grind

/-- Works for the counts of any cell union on either shore. -/
theorem centeredComplement (N r cap n : Nat) (hN : 0 < N)
    (hr : r ≤ N) (hn : n ≤ cap) :
    centered N (N-r) cap (cap-n) = -centered N r cap n := by
  have hp := Rat.natCast_pos.mpr hN
  have hz : (N:Rat) ≠ 0 := by grind
  unfold centered
  rw [castSub cap n hn, castSub N r hr]
  grind

/-- Terms using the marked output site carry exactly one factor t. -/
def marked {ι : Type v} (s : List ι) (uses : ι → Bool) (w : ι → R) (t : R) : R :=
  (s.map (fun a => if uses a then t * w a else w a)).sum

theorem markedAffine {ι : Type v} (s : List ι) (uses : ι → Bool) (w : ι → R) (t : R) :
    marked s uses w t =
      ((s.filter (fun a => !uses a)).map w).sum + t * ((s.filter uses).map w).sum := by
  induction s with
  | nil => simp only [marked, List.filter_nil, List.map_nil, List.sum_nil]; grind
  | cons a s ih =>
    unfold marked at ih ⊢
    cases ha : uses a <;>
      simp only [List.filter_cons, ha, Bool.not_false, Bool.not_true, if_true,
        Bool.false_eq_true, if_false, List.map_cons, List.sum_cons, ih] <;> grind

/-- The constant term retains precisely the site-deleted list. -/
theorem markedConstant {ι : Type v} (s : List ι) (uses : ι → Bool) (w : ι → R) :
    marked s uses w 0 = ((s.filter (fun a => !uses a)).map w).sum := by
  rw [markedAffine, Lean.Grind.Semiring.zero_mul, Lean.Grind.Semiring.add_zero]

/-- Formal product coefficient at order m; no series-convergence input. -/
def coefficient (d h : Nat → R) (m : Nat) : R :=
  ((List.range (m+1)).map (fun i => d i * h (m-i))).sum

/-- For d₀=1, the exact reciprocal recurrence is equivalent to all
coefficients of the product agreeing with the constant series one. -/
theorem reciprocalIff (d h : Nat → R) (hd : d 0 = 1) :
    (∀ m, coefficient d h m = if m = 0 then 1 else 0) ↔
    h 0 = 1 ∧ ∀ m : Nat,
      h (m+1) = -((List.range (m+1)).map (fun i => d (i+1) * h (m-i))).sum := by
  have base : coefficient d h 0 = h 0 := by
    change d 0 * h 0 + 0 = h 0
    rw [hd, Lean.Grind.Semiring.one_mul, Lean.Grind.Semiring.add_zero]
  have step (m : Nat) :
      coefficient d h (m+1) = h (m+1) +
        ((List.range (m+1)).map (fun i => d (i+1) * h (m-i))).sum := by
    unfold coefficient
    rw [List.range_succ_eq_map]
    simp only [List.map_cons, List.map_map, List.sum_cons, Function.comp_def,
      Nat.succ_sub_succ_eq_sub, Nat.sub_zero, hd, Lean.Grind.Semiring.one_mul]
  constructor
  · intro hp
    constructor
    · simpa only [base, if_true] using hp 0
    · intro m
      have hs := hp (m+1)
      rw [step, if_neg (Nat.succ_ne_zero m)] at hs
      grind
  · rintro ⟨hb, hs⟩ m
    cases m with
    | zero => rw [base, hb, if_pos rfl]
    | succ m => rw [step, hs, if_neg (Nat.succ_ne_zero m)]; grind

end Bgs.NativePinnedFermionicProfileGuard
