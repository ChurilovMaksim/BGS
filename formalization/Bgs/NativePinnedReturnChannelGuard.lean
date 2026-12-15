import Lean

/-! Finite algebra of the pinned return channel in a unital associative
ring. No commutation of different matrix coefficients or analytic
power-series argument is used. -/
namespace Bgs.NativePinnedReturnChannelGuard

variable {R : Type u} [Lean.Grind.Ring R]

private theorem sumSnoc (l : List R) (x : R) :
    (l ++ [x]).sum = l.sum + x := by
  induction l with
  | nil => simp only [List.nil_append, List.sum_cons, List.sum_nil]; grind
  | cons a l ih => simp only [List.cons_append, List.sum_cons, ih]; grind

private theorem sumRight (l : List Nat) (f : Nat → R) (Y : R) :
    (l.map (fun i => f i * Y)).sum = (l.map f).sum * Y := by
  induction l with
  | nil => simp only [List.map_nil, List.sum_nil]; grind
  | cons a l ih => simp only [List.map_cons, List.sum_cons, ih]; grind

/-- Ordered substitution, including k=0. -/
theorem powerDifference (X Y : R) (k : Nat) :
    X^k - Y^k =
    ((List.range k).map (fun i => X^i * (X-Y) * Y^(k-1-i))).sum := by
  induction k with
  | zero =>
    change X^0 - Y^0 = 0
    rw [Lean.Grind.Semiring.pow_zero, Lean.Grind.Semiring.pow_zero]
    grind
  | succ k ih =>
    let f := fun i : Nat => X^i * (X-Y) * Y^(k-1-i)
    have hmap : (List.range k).map (fun i => X^i*(X-Y)*Y^(k+1-1-i)) =
        (List.range k).map (fun i => f i * Y) := by
      apply List.map_congr_left
      intro i hi
      have := List.mem_range.mp hi
      unfold f
      rw [show k+1-1-i = k-1-i+1 by omega, Lean.Grind.Semiring.pow_succ,
        ← Lean.Grind.Semiring.mul_assoc]
    rw [List.range_succ, List.map_append, hmap, List.map_cons, List.map_nil,
      sumSnoc, sumRight, show k+1-1-k = 0 by omega, Lean.Grind.Semiring.pow_zero]
    unfold f
    rw [← ih, Lean.Grind.Semiring.pow_succ, Lean.Grind.Semiring.pow_succ]
    grind

/-- Coefficients of I-Phi: the argument B is indexed by gap length. -/
def oneMinus (B : Nat → R) : Nat → R
  | 0 => 1
  | j+1 => -B (j+1)

/-- In either product order, i denotes the coefficient taken from A. -/
def coeff (op : R → R → R) (A D : Nat → R) (k : Nat) : R :=
  ((List.range (k+1)).map (fun i => op (A i) (D (k-i)))).sum

private theorem sumNeg (l : List Nat) (f : Nat → R) :
    (l.map (fun i => -f i)).sum = -(l.map f).sum := by
  induction l with
  | nil => simp only [List.map_nil, List.sum_nil]; grind
  | cons a l ih => simp only [List.map_cons, List.sum_cons, ih]; grind

private theorem recurrence (op : R → R → R) (hl : ∀ a, op 1 a = a)
    (hr : ∀ a, op a 1 = a) (hn : ∀ a b, op a (-b) = -op a b)
    (A B : Nat → R) (hA : A 0 = 1) (m : Nat)
    (h : coeff op A (oneMinus B) (m+1) = 0) :
    B (m+1) = A (m+1) -
      ((List.range m).map (fun i => op (A (i+1)) (B (m-i)))).sum := by
  have hm : (List.range m).map (fun i => op (A (i+1)) (oneMinus B (m-i))) =
      (List.range m).map (fun i => -op (A (i+1)) (B (m-i))) := by
    apply List.map_congr_left
    intro i hi
    have := List.mem_range.mp hi
    rw [show m-i = m-i-1+1 by omega, oneMinus, hn]
  unfold coeff at h
  rw [List.range_succ, List.map_append, List.map_cons, List.map_nil, sumSnoc,
    List.range_succ_eq_map] at h
  simp only [List.map_cons, List.map_map, List.sum_cons, Function.comp_def,
    Nat.succ_sub_succ_eq_sub, Nat.sub_zero, Nat.sub_self, hA, hl,
    show oneMinus B 0 = 1 from rfl, show oneMinus B (m+1) = -B (m+1) from rfl, hr] at h
  rw [hm, sumNeg] at h
  grind

/-- At each positive coefficient separately, the two inverse equations
give the distinct left- and right-ordered first-return recurrences. -/
theorem firstReturns (A B : Nat → R) (hA : A 0 = 1) (m : Nat)
    (hl : coeff (fun x y => x*y) A (oneMinus B) (m+1) = 0)
    (hr : coeff (fun x y => y*x) A (oneMinus B) (m+1) = 0) :
    B (m+1) = A (m+1) -
      ((List.range m).map (fun i => A (i+1) * B (m-i))).sum ∧
    B (m+1) = A (m+1) -
      ((List.range m).map (fun i => B (m-i) * A (i+1))).sum := by
  constructor
  · exact recurrence (fun x y => x*y) (by intro a; grind)
      (by intro a; grind) (by intro a b; grind) A B hA m hl
  · exact recurrence (fun x y => y*x) (by intro a; grind)
      (by intro a; grind) (by intro a b; grind) A B hA m hr

/-- Pascal counts of subsets of labelled slots. -/
def choices : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | k+1, p+1 => choices k p + choices k (p+1)

/-- Count a selected slot in a nonempty marked set: choose the set and
then its root, or choose the root and then the remaining marked slots.
This is the counting factor only, not a weighted trace-cyclicity proof. -/
theorem rootedSlots (k p : Nat) :
    (p+1)*choices (k+1) (p+1) = (k+1)*choices k p := by
  induction k generalizing p with
  | zero => cases p <;> simp [choices]
  | succ k ih =>
    cases p with
    | zero =>
      have h := ih 0
      rw [show choices (k+1+1) 1 = 1 + choices (k+1) 1 from rfl,
        show choices (k+1) 0 = 1 from rfl]
      rw [show choices k 0 = 1 by cases k <;> rfl] at h
      grind
    | succ p =>
      have h := ih p
      have h' := ih (p+1)
      have hs : choices (k+1) (p+1) = choices k p + choices k (p+1) := rfl
      rw [choices]
      grind

end Bgs.NativePinnedReturnChannelGuard
