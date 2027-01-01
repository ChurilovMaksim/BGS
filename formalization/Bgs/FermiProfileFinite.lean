import Lean

/- Verified discrete combinatorial cores. Not the analytic profile extraction,
the stationarity proof, or a formalization of physical BGS. -/
namespace Bgs.FermiProfileFinite

def occupancy : List Bool → Nat
  | [] => 0
  | b :: bs => (if b then 1 else 0) + occupancy bs

def adjacent : Bool → List Bool → Nat
  | _, [] => 0
  | p, b :: bs => (if p && b then 1 else 0) + adjacent b bs

def starts : Bool → List Bool → Nat
  | _, [] => 0
  | p, b :: bs => (if !p && b then 1 else 0) + starts b bs

theorem overlap_plus_runs (p : Bool) (xs : List Bool) :
    adjacent p xs + starts p xs = occupancy xs := by
  induction xs generalizing p with
  | nil => simp [adjacent, starts, occupancy]
  | cons b bs ih =>
    cases p <;> cases b <;> simp [adjacent, starts, occupancy] <;>
      have h := ih false <;> have h' := ih true <;> omega

theorem first_ramp_is_runs (xs : List Bool) :
    occupancy xs - adjacent false xs = starts false xs := by
  have h := overlap_plus_runs false xs
  omega

def zeroCurrent {α : Type} (carrier : α → Int) : α → List α → Prop
  | _, [] => True
  | prev, x :: tail => carrier x - carrier prev = 0 ∧ zeroCurrent carrier x tail

theorem cycle_must_be_monochrome {α : Type} (carrier : α → Int)
    (hinj : ∀ x y, carrier x = carrier y → x = y) (p : α) (xs : List α) :
    zeroCurrent carrier p xs ↔ ∀ x ∈ xs, x = p := by
  induction xs generalizing p with
  | nil => simp [zeroCurrent]
  | cons a xs ih =>
    constructor
    · intro h
      obtain ⟨he, ht⟩ := h
      have hh : a = p := hinj a p (by omega)
      have hr := (ih a).mp ht
      intro x hx
      rcases List.mem_cons.mp hx with h' | h'
      · exact h'.trans hh
      · exact (hr x h').trans hh
    · intro h
      have hh : a = p := h a (by simp)
      refine ⟨by rw [hh]; omega, (ih a).mpr ?_⟩
      intro x hx
      exact (h x (List.mem_cons_of_mem _ hx)).trans hh.symm

def badWeight : List (Nat × Nat) → Nat
  | [] => 0
  | (w, e) :: xs => (if e = 0 then 0 else w) + badWeight xs

def excess : List (Nat × Nat) → Nat
  | [] => 0
  | (w,e) :: xs => w*e + excess xs

theorem nonsine_mass_le_excess (xs : List (Nat × Nat)) :
    badWeight xs ≤ excess xs := by
  induction xs with
  | nil => simp [badWeight, excess]
  | cons p xs ih =>
    rcases p with ⟨w,e⟩
    cases e with
    | zero => simpa [badWeight,excess]
    | succ k =>
      simp [badWeight,excess,Nat.mul_succ]
      omega

theorem injective_sorted_separation (s : Nat → Nat)
    (h : ∀ n, s n + 1 ≤ s (n+1)) (i j : Nat) :
    s i + j ≤ s (i+j) := by
  induction j with
  | zero => simp
  | succ k ih =>
    simp only [Nat.add_succ]
    exact Nat.le_trans (Nat.succ_le_succ ih) (h (i+k))

theorem decreasing_overlap_loss (s a : Nat → Nat)
    (hs : ∀ n, s n + 1 ≤ s (n+1)) (ha : ∀ i j, i ≤ j → a j ≤ a i)
    (i j : Nat) :
    a (s (i+j) - s i) ≤ a j := by
  apply ha
  have h := injective_sorted_separation s hs i j
  omega

end Bgs.FermiProfileFinite
