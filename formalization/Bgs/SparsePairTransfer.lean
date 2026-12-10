import Std

/-!
The discrete two-scale kernel for sparse-label factorial-pair transfer.
A block is the list of occupancies of its fine cells; the containing list
is any family of coarse cells, for example those near an exceptional label.
The estimates are universal, not an enumeration of example spectra.
They do not formalize the circle covering or any spectral limit.
-/
set_option autoImplicit false

namespace Bgs.SparsePairTransfer

/-- Sum of squares of the listed occupancies. -/
def energy : List Nat → Nat
  | [] => 0
  | x :: xs => x * x + energy xs

/-- Number of ordered pairs of distinct labels lying in one listed cell. -/
def sameCell : List Nat → Nat
  | [] => 0
  | x :: xs => x * (x - 1) + sameCell xs

private theorem twice_prod_le (a b : Nat) : 2 * a * b ≤ a * a + b * b := by
  rcases Nat.le_total a b with h | h
  · obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le h
    grind
  · obtain ⟨d,rfl⟩ := Nat.exists_eq_add_of_le h
    grind

private theorem cross_le (a : Nat) (xs : List Nat) :
    2 * a * xs.sum ≤ xs.length * (a*a) + energy xs := by
  induction xs with
  | nil => simp [energy]
  | cons x xs ih =>
    simp only [List.sum_cons, List.length_cons, energy]
    have h := twice_prod_le a x
    grind

/-- Discrete Cauchy--Schwarz for an arbitrary finite occupancy array. -/
theorem sum_sq_le (xs : List Nat) : xs.sum * xs.sum ≤ xs.length * energy xs := by
  induction xs with
  | nil => simp [energy]
  | cons x xs ih =>
    simp only [List.sum_cons, List.length_cons, energy]
    have h := cross_le x xs
    grind

private theorem self_plus_factorial (n : Nat) : n * n = n + n * (n - 1) := by
  cases n with
  | zero => rfl
  | succ n => simp [Nat.mul_succ, Nat.add_comm]

theorem energy_eq (xs : List Nat) : energy xs = xs.sum + sameCell xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [energy, sameCell, List.sum_cons, ih, self_plus_factorial x]
    omega

/-- Coarse-cell counts obtained by summing the fine cells of each block. -/
def coarse (blocks : List (List Nat)) := blocks.map List.sum

/-- The selected population squared is controlled by how many coarse cells were
selected and their total squared occupancy. -/
theorem sparse_mass (blocks : List (List Nat)) :
    (coarse blocks).sum * (coarse blocks).sum ≤ blocks.length * energy (coarse blocks) := by
  simpa [coarse] using sum_sq_le (coarse blocks)

/-- Finite two-scale bound.  Every selected coarse cell is split into at most K
fine cells; ordered same-fine-cell pairs are counted without the diagonal. -/
theorem refine_selected (K : Nat) (blocks : List (List Nat))
    (hK : ∀ b ∈ blocks, b.length ≤ K) :
    energy (coarse blocks) ≤ K * ((coarse blocks).sum + (blocks.map sameCell).sum) := by
  induction blocks with
  | nil => simp [coarse, energy]
  | cons b bs ih =>
    have hb : b.length ≤ K := hK b (by simp)
    have hbs : ∀ t ∈ bs, t.length ≤ K := fun t ht => hK t (by simp [ht])
    have h₁ := Nat.le_trans (sum_sq_le b) (Nat.mul_le_mul_right (energy b) hb)
    rw [energy_eq] at h₁
    have h₂ := ih hbs
    simp only [coarse, List.map_cons, List.sum_cons, energy] at h₂ ⊢
    grind

/-- If at most D times the selected coarse energy bounds the bad ordered
pairs, and P dominates their selected fine-cell pairs, this is the exact
finite estimate before choosing a cutoff or taking any limit. -/
theorem sparse_bad_pair_bound (K D B P : Nat) (blocks : List (List Nat))
    (hK : ∀ b ∈ blocks, b.length ≤ K)
    (hB : B ≤ D * energy (coarse blocks))
    (hP : (blocks.map sameCell).sum ≤ P) :
    B ≤ D * K * ((coarse blocks).sum + P) := by
  have t := Nat.le_trans (refine_selected K blocks hK)
    (Nat.mul_le_mul_left K (Nat.add_le_add_left hP (coarse blocks).sum))
  rw [Nat.mul_assoc]
  exact Nat.le_trans hB (Nat.mul_le_mul_left D t)

/-- A coarse cell holding at least twice as many labels as subcells has its
entire squared occupation paid for by same-fine-cell factorial pairs. -/
theorem high_cell (K : Nat) (b : List Nat) (hK : b.length ≤ K)
    (hh : 2*K ≤ b.sum) : b.sum * b.sum ≤ 2*K * sameCell b := by
  have hc := Nat.le_trans (sum_sq_le b) (Nat.mul_le_mul_right (energy b) hK)
  rw [energy_eq] at hc
  have ht := Nat.mul_le_mul_right b.sum hh
  grind

/-- Uniform two-block estimate for pairs with a marked first label.  Summing
over ordered neighboring coarse blocks of degree D gives a bound in terms
of D times the number of marked labels and twice D times the fine pairs.
No global second-moment bound or asymptotic hypothesis is required. -/
theorem bad_cross (K : Nat) (a b : List Nat) (x : Nat) (hx : x ≤ a.sum)
    (ha : a.length ≤ K) (hb : b.length ≤ K) :
    x * b.sum ≤ 2*K * (x + sameCell a + sameCell b) := by
  by_cases h : b.sum ≤ 2*K
  · have t := Nat.mul_le_mul_left x h
    grind
  · have hh : 2*K ≤ b.sum := by omega
    rcases Nat.le_total a.sum b.sum with hab | hba
    · have h₁ := Nat.mul_le_mul_right b.sum (Nat.le_trans hx hab)
      have h₂ := high_cell K b hb hh
      grind
    · have h₁ := Nat.mul_le_mul hx hba
      have h₂ := high_cell K a ha (Nat.le_trans hh hba)
      grind

#print axioms high_cell
#print axioms bad_cross
#print axioms sparse_mass
#print axioms refine_selected
#print axioms sparse_bad_pair_bound
end Bgs.SparsePairTransfer
