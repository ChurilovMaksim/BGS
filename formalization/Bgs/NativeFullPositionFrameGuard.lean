import Lean

/-! BGS-TRACE-750. The finite rational Schur bound with its geometric
row budget, and the centered readout identity. No formalization of the fixed-lag semiclassical input,
operator limits, spectral calculus or BGS. -/
namespace Bgs.NativeFullPositionFrameGuard

variable {ι : Type}

/-- Finite sum on a list of labels (e.g. `List.finRange L`). -/
def total (s : List ι) (f : ι → Rat) : Rat := (s.map f).sum

private theorem totalMono (s : List ι) {f g : ι → Rat}
    (h : ∀ i ∈ s, f i ≤ g i) : total s f ≤ total s g := by
  induction s with
  | nil => exact Rat.le_refl
  | cons i s ih =>
    have hi := h i List.mem_cons_self
    have hs := ih (fun j hj => h j (List.mem_cons_of_mem i hj))
    simp only [total, List.map_cons, List.sum_cons] at hs ⊢
    exact Rat.le_trans (Rat.add_le_add_right.mpr hi) (Rat.add_le_add_left.mpr hs)

private theorem totalAdd (s : List ι) (f g : ι → Rat) :
    total s (fun i => f i + g i) = total s f + total s g := by
  induction s with
  | nil => exact (Rat.zero_add 0).symm
  | cons i s ih =>
    simp only [total, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih]
    simp only [Rat.add_assoc, Rat.add_left_comm]

private theorem totalMul (s : List ι) (c : Rat) (f : ι → Rat) :
    total s (fun i => c * f i) = c * total s f := by
  induction s with
  | nil => exact (Rat.mul_zero c).symm
  | cons i s ih =>
    simp only [total, List.map_cons, List.sum_cons] at ih ⊢
    rw [ih, Rat.mul_add]

private theorem totalSwap (s t : List ι) (f : ι → ι → Rat) :
    total s (fun i => total t (f i)) =
    total t (fun j => total s (fun i => f i j)) := by
  induction s with
  | nil =>
    change 0 = total t (fun _ => 0)
    induction t with
    | nil => rfl
    | cons i t ih =>
      simp only [total, List.map_cons, List.sum_cons, Rat.zero_add] at ih ⊢
      exact ih
  | cons i s ih =>
    change total t (f i) + total s (fun j => total t (f j)) =
      total t (fun j => f i j + total s (fun k => f k j))
    rw [ih, totalAdd]

private theorem squareNonneg (x : Rat) : 0 ≤ x*x := by
  rcases (Rat.le_total : 0 ≤ x ∨ x ≤ 0) with h | h
  · exact Rat.mul_nonneg h h
  · have hn : 0 ≤ -x := by grind
    have := Rat.mul_nonneg hn hn
    grind

private theorem diagonalBound (s : List ι) (A : ι → ι → Rat) (x : ι → Rat)
    (C : Rat) (hr : ∀ i ∈ s, total s (A i) ≤ C) :
    total s (fun i => total s (fun j => (x i*x i) * A i j)) ≤
      C * total s (fun i => x i*x i) := by
  rw [← totalMul]
  apply totalMono
  intro i hi
  rw [totalMul, Rat.mul_comm C]
  exact Rat.mul_le_mul_of_nonneg_left (hr i hi) (squareNonneg (x i))

/-- Symmetric Schur test in quadratic-form form. The nonnegative
majorant A controls block norms; x can be any rational vector. -/
theorem symmetricSchur (s : List ι) (A : ι → ι → Rat) (x : ι → Rat)
    (C : Rat) (hn : ∀ i ∈ s, ∀ j ∈ s, 0 ≤ A i j)
    (hs : ∀ i ∈ s, ∀ j ∈ s, A i j = A j i)
    (hr : ∀ i ∈ s, total s (A i) ≤ C) :
    total s (fun i => total s (fun j => A i j * (x i*x j))) ≤
      C * total s (fun i => x i*x i) := by
  let d := fun i j => (x i*x i) * A i j
  have hd : total s (fun i => total s (d i)) ≤
      C * total s (fun i => x i*x i) := diagonalBound s A x C hr
  have hpair : ∀ i ∈ s, ∀ j ∈ s,
      2 * (A i j * (x i*x j)) ≤ d i j + d j i := by
    intro i hi j hj
    have hm := Rat.mul_nonneg (hn i hi j hj) (squareNonneg (x i-x j))
    unfold d
    rw [← hs i hi j hj]
    grind
  have hb : total s (fun i => total s (fun j => 2 * (A i j * (x i*x j)))) ≤
      total s (fun i => total s (fun j => d i j + d j i)) :=
    totalMono s (fun i hi => totalMono s (hpair i hi))
  simp only [totalMul, totalAdd] at hb
  rw [← totalSwap s s d] at hb
  grind

def theta : Rat := 7999/8000

/-- One-sided off-diagonal envelope without epsilon. -/
def lagSum (n : Nat) : Rat :=
  total (List.range n) (fun k => ((k:Rat)+1) * theta^k)

/-- Exact finite sum including the nonnegative remainder. -/
theorem lagSumExact (n : Nat) :
    lagSum n + (64000000 + 8000*(n:Rat)) * theta^n = 64000000 := by
  induction n with
  | zero =>
    have hz : lagSum 0 = 0 := rfl
    rw [hz, Rat.pow_zero]
    grind
  | succ n ih =>
    have step : lagSum (n+1) = lagSum n + ((n:Rat)+1) * theta^n := by
      simp only [lagSum, total, List.range_succ, List.map_append,
        List.map_cons, List.map_nil, List.sum_append, List.sum_singleton]
    rw [step, Rat.pow_succ, Rat.natCast_add]
    unfold theta at ih ⊢
    grind

theorem lagSumBound (n : Nat) : lagSum n ≤ 64000000 := by
  have hn : 0 ≤ (n:Rat) := Rat.natCast_nonneg
  have hp : 0 ≤ theta^n := Rat.pow_nonneg (by unfold theta; grind)
  have ht := Rat.mul_nonneg (show 0 ≤ 64000000 + 8000*(n:Rat) by grind) hp
  have he := lagSumExact n
  grind

/-- Two arbitrary side lengths, with the diagonal one retained and
the conservative epsilon=10^(-56) bound substituted. -/
theorem rowBudget (l r : Nat) :
    1 + (lagSum l + lagSum r)/10^56 < 1 + (2:Rat)/10^48 := by
  have hl := lagSumBound l
  have hr := lagSumBound r
  grind

/-- Finite scalar form of the block argument. G contains the actual
quadratic contributions; delta is a common additive row error. -/
theorem blockFrame (s : List ι) (A G : ι → ι → Rat) (x : ι → Rat)
    (left right : ι → Nat) (delta : Rat)
    (hn : ∀ i ∈ s, ∀ j ∈ s, 0 ≤ A i j)
    (hs : ∀ i ∈ s, ∀ j ∈ s, A i j = A j i)
    (hg : ∀ i ∈ s, ∀ j ∈ s, G i j ≤ A i j * (x i*x j))
    (hr : ∀ i ∈ s, total s (A i) ≤
      1 + (lagSum (left i) + lagSum (right i))/10^56 + delta) :
    total s (fun i => total s (G i)) ≤
      (1 + 2/10^48 + delta) * total s (fun i => x i*x i) := by
  refine Rat.le_trans (totalMono s (fun i hi => totalMono s (hg i hi))) ?_
  apply symmetricSchur s A x _ hn hs
  intro i hi
  exact Rat.le_trans (hr i hi) (Rat.add_le_add_right.mpr
    (Rat.le_of_lt (rowBudget (left i) (right i))))

/-- One row of (B-J)g = B(g-mean(g)) for c=1/N. The only required
input is the row normalization, not any assertion about eigenvectors. -/
theorem centeredReadout (s : List ι) (p g : ι → Rat) (c : Rat)
    (hp : total s p = 1) :
    total s (fun i => (p i - c) * g i) =
      total s (fun i => p i * (g i - c * total s g)) := by
  have h₁ : (fun i => (p i - c) * g i) =
      (fun i => p i*g i + (-c)*g i) := by funext i; grind
  have h₂ : (fun i => p i * (g i - c * total s g)) =
      (fun i => p i*g i + (-(c * total s g))*p i) := by funext i; grind
  rw [h₁, h₂, totalAdd, totalAdd, totalMul, totalMul, hp]
  grind

end Bgs.NativeFullPositionFrameGuard
