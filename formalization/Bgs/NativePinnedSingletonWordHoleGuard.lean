import Lean

/-!
Directed-entry deletion and cyclic rooting for singleton-site words.
Only finite algebra: no analytic limit or signed path estimate.
-/
namespace Bgs.NativePinnedSingletonWordHoleGuard

variable {R : Type u} [Lean.Grind.CommRing R]
variable {ι : Type v} [DecidableEq ι]

/-- Supply any row list and signed assignments. Taking all rows and
all permutations with their signs gives the Leibniz determinant. -/
def leib (rows : List ι) (terms : List (ι → ι)) (sign : (ι → ι) → R)
    (A : ι → ι → R) : R :=
  (terms.map (fun σ => sign σ * (rows.map (fun i => A i (σ i))).prod)).sum

/-- Transposed cofactor: the varying entry is A b a, not A a b. -/
def adjEntry (rows : List ι) (terms : List (ι → ι)) (sign : (ι → ι) → R)
    (A : ι → ι → R) (a b : ι) : R :=
  (terms.map (fun σ => if σ b = a then
    sign σ * ((rows.erase b).map (fun i => A i (σ i))).prod else 0)).sum

def addEntry (A : ι → ι → R) (b a : ι) (t : R) (i j : ι) : R :=
  if i = b ∧ j = a then A i j + t else A i j

private theorem factor (f : ι → R) (rows : List ι) (b : ι) (hb : b ∈ rows) :
    (rows.map f).prod = f b * ((rows.erase b).map f).prod := by
  induction rows with
  | nil => simp at hb
  | cons i rows ih =>
    by_cases h : i = b
    · subst i
      rw [List.erase_cons_head, List.map_cons, List.prod_cons]
    · have hnot : ¬ (i == b) = true := by simpa using h
      rw [List.erase_cons_tail hnot, List.map_cons, List.prod_cons,
        List.map_cons, List.prod_cons, ih ((List.mem_cons.mp hb).resolve_left (Ne.symm h))]
      grind

/-- In a commutative ring the update is affine, even at a singular A. -/
theorem directedUpdate (rows : List ι) (terms : List (ι → ι)) (sign : (ι → ι) → R)
    (A : ι → ι → R) (b a : ι) (t : R) (hr : rows.Nodup) (hb : b ∈ rows) :
    leib rows terms sign (addEntry A b a t) =
    leib rows terms sign A + t * adjEntry rows terms sign A a b := by
  induction terms with
  | nil => simp only [leib, adjEntry, List.map_nil, List.sum_nil]; grind
  | cons σ terms ih =>
    have hrest : (rows.erase b).map (fun i => addEntry A b a t i (σ i)) =
        (rows.erase b).map (fun i => A i (σ i)) := by
      apply List.map_congr_left
      intro i hi
      have h := (hr.mem_erase_iff.mp hi).1
      simp only [addEntry, h, false_and, if_false]
    unfold leib adjEntry at ih ⊢
    simp only [List.map_cons, List.sum_cons]
    rw [factor (fun i => addEntry A b a t i (σ i)) rows b hb,
      factor (fun i => A i (σ i)) rows b hb, hrest, ih]
    by_cases h : σ b = a <;> simp only [addEntry, h, and_self, and_false, if_true, if_false] <;> grind

def pencil (z : R) (U : ι → ι → R) (i j : ι) : R :=
  (if i = j then 1 else 0) - z * U i j

def deleteEdge (U : ι → ι → R) (b a i j : ι) : R :=
  if i = b ∧ j = a then 0 else U i j

theorem edgeHole (rows : List ι) (terms : List (ι → ι)) (sign : (ι → ι) → R)
    (U : ι → ι → R) (b a : ι) (z : R) (hr : rows.Nodup) (hb : b ∈ rows) :
    leib rows terms sign (pencil z (deleteEdge U b a)) =
    leib rows terms sign (pencil z U) +
      z * U b a * adjEntry rows terms sign (pencil z U) a b := by
  have he : pencil z (deleteEdge U b a) = addEntry (pencil z U) b a (z * U b a) := by
    funext i j
    by_cases h : i = b ∧ j = a
    · obtain ⟨rfl, rfl⟩ := h
      simp only [pencil, deleteEdge, addEntry, and_self, if_true]
      grind
    · simp only [pencil, deleteEdge, addEntry, h, if_false]
  rw [he, directedUpdate rows terms sign _ _ _ _ hr hb]

section Rooting

attribute [local instance] Lean.Grind.Semiring.natCast

variable {α : Type w} {β : Type x}

private theorem permSum {l r : List R} (h : l.Perm r) : l.sum = r.sum := by
  induction h with
  | nil => rfl
  | cons _ _ ih => rw [List.sum_cons, List.sum_cons, ih]
  | swap => simp only [List.sum_cons]; grind
  | trans _ _ h₁ h₂ => exact h₁.trans h₂

private theorem sumAdd (l : List α) (f g : α → R) :
    (l.map (fun x => f x + g x)).sum = (l.map f).sum + (l.map g).sum := by
  induction l with
  | nil => simp only [List.map_nil, List.sum_nil]; grind
  | cons a l ih => simp only [List.map_cons, List.sum_cons, ih]; grind

private theorem hitSum (dates : List β) (hit : β → Bool) (x : R) :
    (dates.map (fun i => if hit i then x else 0)).sum =
    (Nat.cast (dates.filter hit).length : R) * x := by
  induction dates with
  | nil =>
    simp only [List.map_nil, List.sum_nil, List.filter_nil, List.length_nil,
      Lean.Grind.Semiring.natCast_zero]
    grind
  | cons i dates ih =>
    cases h : hit i <;>
      simp only [List.filter_cons, h, Bool.false_eq_true, if_true, if_false,
        List.map_cons, List.sum_cons, List.length_cons, Lean.Grind.Semiring.natCast_succ,
        ih] <;> grind

def rooted (sets : List α) (hit : α → β → Bool) (w : α → R) (i : β) : R :=
  (sets.map (fun S => if hit S i then w S else 0)).sum

private theorem allRoots (dates : List β) (sets : List α) (hit : α → β → Bool)
    (w : α → R) (k : Nat) (hk : ∀ S ∈ sets, (dates.filter (hit S)).length = k) :
    (dates.map (rooted sets hit w)).sum = (Nat.cast k : R) * (sets.map w).sum := by
  induction sets with
  | nil =>
    have h := hitSum dates (fun _ => true) (0:R)
    change (dates.map (fun _ => (0:R))).sum = Nat.cast k * (0:R)
    simp only [if_true] at h
    grind
  | cons S sets ih =>
    have hs := hk S (by simp)
    have ht := ih (fun T h => hk T (by simp [h]))
    change (dates.map (fun i => (if hit S i then w S else 0) +
      rooted sets hit w i)).sum = _
    rw [sumAdd dates (fun i => if hit S i then w S else 0) (rooted sets hit w),
      hitSum, hs, ht, List.map_cons, List.sum_cons]
    grind

/-- For weighted sets with k marks and a shift action carrying each
specified date to the origin, k times the total equals m times the
origin-rooted weight (m = dates.length). No freeness is assumed: a
periodic set may have a nontrivial stabilizer. The action and the
preservation of the weights are hypotheses, not a path expansion. -/
theorem cyclicRooting (dates : List β) (sets : List α) (hit : α → β → Bool)
    (w : α → R) (k : Nat) (origin : β) (shift : β → α → α)
    (hk : ∀ S ∈ sets, (dates.filter (hit S)).length = k)
    (hp : ∀ i ∈ dates, (sets.map (shift i)).Perm sets)
    (he : ∀ i ∈ dates, ∀ S ∈ sets,
      hit (shift i S) origin = hit S i ∧ w (shift i S) = w S) :
    (Nat.cast k : R) * (sets.map w).sum = (Nat.cast dates.length : R) * rooted sets hit w origin := by
  have hm : dates.map (rooted sets hit w) =
      dates.map (fun _ => rooted sets hit w origin) := by
    apply List.map_congr_left
    intro i hi
    have hs := permSum ((hp i hi).map (fun S => if hit S origin then w S else 0))
    unfold rooted
    rw [← hs, List.map_map]
    congr 1
    apply List.map_congr_left
    intro S hS
    obtain ⟨h₁, h₂⟩ := he i hi S hS
    simp only [Function.comp_def, h₁, h₂]
  rw [← allRoots dates sets hit w k hk, hm]
  have hat : dates.filter (fun _ => true) = dates := by
    clear hk hp he hm
    induction dates with
    | nil => rfl
    | cons i l ih => simp only [List.filter_cons, if_true, ih]
  simpa only [hat, if_true] using hitSum dates (fun _ => true) (rooted sets hit w origin)

end Rooting

end Bgs.NativePinnedSingletonWordHoleGuard
