import Std

/-! Exact finite arithmetic and a general cleared-denominator budget lemma for the
physical endpoint clock-capacity proof. No claims here about Anosov dynamics,
Lüders instruments, entropy, or the large-N operator law. -/
namespace Bgs.EdgeClockCapacity

def charged : List (Nat × Nat) → Nat
  | [] => 0
  | a :: xs => a.1 + charged xs

def budget : List (Nat × Nat) → Nat
  | [] => 0
  | a :: xs => a.2 + budget xs

/-- Summing success weights cannot cost more than summing row budgets. -/
theorem sum_charge_le (xs : List (Nat × Nat))
    (h : ∀ a ∈ xs, a.1 ≤ a.2) : charged xs ≤ budget xs := by
  induction xs with
  | nil => exact Nat.le_refl 0
  | cons a xs ih =>
    exact Nat.add_le_add (h a (by simp))
      (ih (fun b hb => h b (List.mem_cons_of_mem _ hb)))

/-- If every success is at least s in common denominator units, this is a
lower bound on the total success; does not assume the decoder is commuting. -/
theorem tally_lower (xs : List (Nat × Nat)) (s : Nat)
    (h : ∀ a ∈ xs, s ≤ a.1) : xs.length * s ≤ charged xs := by
  induction xs with
  | nil => simp [charged]
  | cons a xs ih =>
    simp only [List.length_cons, Nat.succ_mul, charged]
    rw [Nat.add_comm (xs.length * s) s]
    exact Nat.add_le_add (h a (by simp))
      (ih (fun b hb => h b (List.mem_cons_of_mem _ hb)))

/-- Cleared-denominator shadow of the fixed-dimensional word-decoding bound.
Analytically, rho<=I supplies the row inequalities and POVM normalization the
total trace budget. This theorem handles the exact finite summation. -/
theorem uniform_word_budget (xs : List (Nat × Nat)) (k s N q : Nat)
    (words : xs.length = 2^k)
    (success : ∀ a ∈ xs, s ≤ a.1)
    (rows : ∀ a ∈ xs, a.1 ≤ a.2)
    (capacity : budget xs ≤ N*q) : 2^k*s ≤ N*q := by
  rw [← words]
  exact Nat.le_trans (tally_lower xs s success)
    (Nat.le_trans (sum_charge_le xs rows) capacity)

abbrev Pt := Int × Int
def act (v : Pt) : Pt := (3*v.1-4*v.2, -2*v.1+3*v.2)
def actInv (v : Pt) : Pt := (3*v.1+4*v.2, 2*v.1+3*v.2)
def iterate (f : Pt → Pt) : Nat → Pt → Pt
  | 0,v => v
  | n+1,v => f (iterate f n v)
def numerY : Pt := (2,1) -- common denominator 8
def homNumer : Pt :=
  let v := iterate act 16 numerY; let w := iterate actInv 16 numerY
  (v.1-w.1,v.2-w.2)

theorem exact_homoclinic_numerator :
    homNumer = (8*(-313506783024),8*(-313506783024)) := by decide
theorem phase_cell_margins :
    49 < 2*(5:Nat)^2 ∧ 84*(5:Nat)^4*40 < 3*29^4 ∧
    38*40 - 3*100 > 30*(40:Nat) ∧ (5:Nat)^2 > 6 := by decide

def syndrome (w : Nat) : Nat :=
  (List.range 7).foldl (fun s i => if w.testBit i then s ^^^ (i+1) else s) 0
def centers := (List.range 128).filter (fun w => syndrome w == 0)
def withinOne (w c : Nat) : Bool :=
  let u := w ^^^ c
  u == 0 || (List.range 7).any (fun i => u == 2^i)
def decode (w : Nat) : Nat :=
  let s := syndrome w
  if s == 0 then w else w ^^^ 2^(s-1)
set_option maxRecDepth 10000
set_option maxHeartbeats 10000000

theorem hamming_centers : centers.length = 16 := by decide
/-- Each seven-bit message is assigned a valid center at Hamming distance at
most one; each of the 16 centers is fixed. Exact and one-error bounds attain
16/128 and 128/128 in the associated 16-level classical encoding. -/
theorem hamming_cover :
    ((List.range 128).all (fun w => centers.contains (decode w) && withinOne w (decode w))) = true
    ∧ (centers.all (fun c => decode c == c)) = true
    ∧ ((List.range 128).filter (fun w => decode w == w)).length = 16 := by decide

#print axioms uniform_word_budget
#print axioms exact_homoclinic_numerator
#print axioms phase_cell_margins
#print axioms hamming_centers
#print axioms hamming_cover
end Bgs.EdgeClockCapacity
