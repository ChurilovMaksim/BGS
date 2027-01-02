import Lean
namespace Bgs.ColoredMatrixFinite

/- Finite elementary cores, not the analytic DPP classification. -/
theorem mass_cap (xs : List Nat) (m : Nat) (h : ∀ x ∈ xs, m ≤ x) :
    m*xs.length ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun y hy => h y (List.mem_cons_of_mem _ hy))
    simp [Nat.mul_succ]
    omega

def top (xs : List Nat) : Nat := xs.foldl max 0

def lowerMass (x : Nat) (xs : List Nat) : Nat :=
  (xs.filter fun y => decide (x ≤ y)).length

theorem filtered_mass_bound (xs : List Nat) (x : Nat) :
    (xs.filter fun y => decide (x ≤ y)).sum ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons y ys ih =>
    by_cases hy : x ≤ y
    · simp [hy]; omega
    · simp [hy]; omega

theorem uniform_tail_bound (xs : List Nat) (x : Nat) :
    x*lowerMass x xs ≤ xs.sum := by
  have hc : x* (xs.filter fun y => decide (x ≤ y)).length ≤
    (xs.filter fun y => decide (x ≤ y)).sum := mass_cap _ x (by
      intro y hy
      have hh := List.mem_filter.mp hy
      exact of_decide_eq_true hh.2)
  have hc' := filtered_mass_bound xs x
  unfold lowerMass
  omega

/- One term of a finite high-band spectral overlap can never exceed its whole
nonnegative mass. -/
theorem tail_product_cap (a b q : Nat) (ha : a ≤ q) (hb : b ≤ q) :
    a*b ≤ q*q := Nat.mul_le_mul ha hb

def triangular : Nat → Nat
 | 0 => 0
 | k+1 => triangular k + k

theorem triangle_sum (k : Nat) : 2*triangular k = k*(k-1) := by
  induction k with
  | zero => simp [triangular]
  | succ k ih =>
    cases k with
    | zero => simp [triangular]
    | succ k =>
      simp [triangular, Nat.mul_add, Nat.add_mul] at ih ⊢
      omega

/- Exact rational inequalities after clearing positive denominators in the
universal negative-association ramp floor. -/
theorem na_floor_left_margin :
    (44:Nat)^2 * 110 * 9 < 4*7^2*10000 := by decide
theorem na_floor_right_margin :
    (5:Nat)*10000*3+80*32*3 <32*10000 := by decide

end Bgs.ColoredMatrixFinite
