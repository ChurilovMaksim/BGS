import Std

/-!
Finite combinatorial part of the short intensity-block rank theorem.
Coordinates are integral after clearing the fixed rational denominators.
UpperFree records only consequences of taking the largest independent
positive gaps. The valuation, Galois and transcendence arguments are not
part of this file.
-/
set_option autoImplicit false

namespace Bgs.NativeShortBlockRankGuard

variable {α ι : Type}

def gap (p : α → ι → Int) (a b : α) : ι → Int := fun j => p a j - p b j

/-- Consequences of ordering distinct vertices and selecting an initial
    segment of rationally independent positive gap vectors. -/
structure UpperFree (p : α → ι → Int) (hi lo : α) (S : (ι → Int) → Prop) : Prop where
  points : ∀ a b, (∀ j, p a j = p b j) → a = b
  nonzero : ∀ a b, S (gap p a b) → a ≠ b
  top : ∀ a b, S (gap p a b) → S (gap p hi b)
  bot : ∀ a b, S (gap p a b) → S (gap p a lo)
  four : ∀ u v w z, S u → S v → S w → S z →
    (∀ j, u j + v j = w j + z j) → u = w ∨ u = z
  three : ∀ u v w, S u → S v → S w → (∀ j, u j + v j = w j) → False

variable {p : α → ι → Int} {hi lo : α} {S : (ι → Int) → Prop}

theorem star (h : UpperFree p hi lo S) {a b : α}
    (hab : S (gap p a b)) : a = hi ∨ b = lo := by
  have ht := h.top a b hab
  have hb := h.bot a b hab
  have hd := h.bot hi b ht
  have q := h.four _ _ _ _ hab hd ht hb (by
    intro j
    unfold gap
    omega)
  rcases q with q | q
  · left
    apply h.points
    intro j
    have e := congrFun q j
    unfold gap at e
    omega
  · right
    apply h.points
    intro j
    have e := congrFun q j
    unfold gap at e
    omega

theorem no_double_leaf (h : UpperFree p hi lo S) {a : α}
    (ht : S (gap p hi a)) (hb : S (gap p a lo)) : False := by
  apply h.three _ _ _ ht hb (h.bot hi a ht)
  intro j
  unfold gap
  omega

variable [DecidableEq α]

def leaf (high : α) (e : α × α) : α := if e.1 = high then e.2 else e.1

theorem leaf_injective (h : UpperFree p hi lo S) (e f : α × α)
    (he : S (gap p e.1 e.2)) (hf : S (gap p f.1 f.2))
    (hl : leaf hi e = leaf hi f) : e = f := by
  rcases e with ⟨a,b⟩
  rcases f with ⟨c,d⟩
  change S (gap p a b) at he
  change S (gap p c d) at hf
  by_cases ha : a = hi
  · subst a
    by_cases hc : c = hi
    · subst c
      simp [leaf] at hl
      subst d
      rfl
    · have hd := (star h hf).resolve_left hc
      subst d
      simp [leaf,hc] at hl
      subst b
      exact (no_double_leaf h he hf).elim
  · have hb := (star h he).resolve_left ha
    subst b
    by_cases hc : c = hi
    · subst c
      simp [leaf,ha] at hl
      subst d
      exact (no_double_leaf h hf he).elim
    · have hd := (star h hf).resolve_left hc
      subst d
      simp [leaf,ha,hc] at hl
      subst c
      rfl

theorem map_nodup_on {A B : Type} {xs : List A} (f : A → B) (hn : xs.Nodup)
    (inj : ∀ a ∈ xs, ∀ b ∈ xs, f a = f b → a = b) :
    (xs.map f).Nodup := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    rw [List.nodup_cons] at hn
    rw [List.map_cons, List.nodup_cons]
    constructor
    · intro hm
      obtain ⟨b,hb,eq⟩ := List.mem_map.mp hm
      have ba := inj b (by simp [hb]) a (by simp) eq
      subst b
      exact hn.1 hb
    · exact ih hn.2 (fun u hu v hv => inj u (by simp [hu]) v (by simp [hv]))

/-- The selected oriented pairs inject into the vertices other than hi.
    The diameter itself uses up the leaf lo. -/
theorem star_budget (h : UpperFree p hi lo S)
    (es : List (α × α)) (tail : List α) (hn : es.Nodup)
    (hs : ∀ e ∈ es, S (gap p e.1 e.2))
    (hv : ∀ e ∈ es, e.1 ∈ hi :: tail ∧ e.2 ∈ hi :: tail) :
    es.length + 1 ≤ (hi :: tail).length := by
  have hm := map_nodup_on (leaf hi) hn
    (fun e he f hf => leaf_injective h e f (hs e he) (hs f hf))
  have sub : es.map (leaf hi) ⊆ tail := by
    intro x hx
    obtain ⟨e,he,rfl⟩ := List.mem_map.mp hx
    obtain ⟨ha,hb⟩ := hv e he
    rw [List.mem_cons] at ha hb
    have hne := h.nonzero _ _ (hs e he)
    by_cases eh : e.1 = hi
    · rw [leaf,if_pos eh]
      exact hb.resolve_left (fun eq => hne (eh.trans eq.symm))
    · rw [leaf,if_neg eh]
      exact ha.resolve_left eh
  have q := hm.length_le_of_subset sub
  rw [List.length_map] at q
  simpa using q

def side (high : α) (e : α × α) : Bool := decide (e.1 = high)

theorem same_side (h : UpperFree p hi lo S) (e f : α × α)
    (he : S (gap p e.1 e.2)) (hf : S (gap p f.1 f.2))
    (hg : gap p e.1 e.2 = gap p f.1 f.2)
    (hs : side hi e = side hi f) : e = f := by
  have iff : e.1 = hi ↔ f.1 = hi := by simpa [side] using hs
  by_cases eh : e.1 = hi
  · have fh := iff.mp eh
    apply Prod.ext (eh.trans fh.symm)
    apply h.points
    intro j
    have eq := congrFun hg j
    unfold gap at eq
    rw [eh,fh] at eq
    omega
  · have fh : f.1 ≠ hi := fun q => eh (iff.mpr q)
    have el := (star h he).resolve_left eh
    have fl := (star h hf).resolve_left fh
    refine Prod.ext ?_ (el.trans fl.symm)
    apply h.points
    intro j
    have eq := congrFun hg j
    unfold gap at eq
    rw [el,fl] at eq
    omega

/-- Each one of the independent selected gap vectors has at most
    two representations, even when the ambient ordered set has ties
    between different pairs. -/
theorem tie_budget (h : UpperFree p hi lo S) (es : List (α × α))
    (hn : es.Nodup) (hs : ∀ e ∈ es, S (gap p e.1 e.2))
    (hg : ∀ e ∈ es, ∀ f ∈ es, gap p e.1 e.2 = gap p f.1 f.2) :
    es.length ≤ 2 := by
  have hm := map_nodup_on (side hi) hn (fun e he f hf =>
    same_side h e f (hs e he) (hs f hf) (hg e he f hf))
  have sub : es.map (side hi) ⊆ [false,true] := by
    intro b _
    cases b <;> simp
  simpa using hm.length_le_of_subset sub

omit [DecidableEq α] in
theorem diameter_unique (h : UpperFree p hi lo S)
    {a b : α} (he : S (gap p a b)) (hg : gap p a b = gap p hi lo) :
    a = hi ∧ b = lo := by
  rcases star h he with ha | hb
  · subst a
    refine ⟨rfl, h.points b lo ?_⟩
    intro j
    have eq := congrFun hg j
    unfold gap at eq
    omega
  · subst b
    refine ⟨h.points a hi ?_, rfl⟩
    intro j
    have eq := congrFun hg j
    unfold gap at eq
    omega

/-- One diameter representation, at most two at each later level. -/
theorem prefix_tie_sum (tail : List Nat) (ht : ∀ x ∈ tail, x ≤ 2) :
    (1 :: tail).sum ≤ 2 * (1 :: tail).length - 1 := by
  have h : tail.sum ≤ 2 * tail.length := by
    induction tail with
    | nil => simp
    | cons x xs ih =>
      have hx := ht x (by simp)
      have ht' := ih (fun y hy => ht y (by simp [hy]))
      rw [List.sum_cons,List.length_cons]
      omega
  rw [List.sum_cons,List.length_cons]
  omega

def coverage (N d L : Nat) : Nat :=
  min d (max ((L+1)/2) (d+L+1-N))

/-- W10 gives the total selected pairs ≤ N−1, with at least one
    representation reserved for each of the d−l later levels. -/
theorem window_fits (N d L pairs : Nat)
    (hcount : pairs + (d - coverage N d L) + 1 ≤ N)
    (htie : pairs ≤ 2 * coverage N d L - 1) : pairs ≤ L := by
  unfold coverage at *
  omega

theorem full_threshold (N d L : Nat)
    (h : min (N-1) (2*d-1) ≤ L) : coverage N d L = d := by
  unfold coverage
  omega

theorem strict_heisenberg (N d : Nat) : coverage N d (N-1) = d := by
  exact full_threshold N d (N-1) (Nat.min_le_left _ _)

#print axioms star
#print axioms no_double_leaf
#print axioms star_budget
#print axioms tie_budget
#print axioms diameter_unique
#print axioms prefix_tie_sum
#print axioms window_fits
#print axioms full_threshold
#print axioms strict_heisenberg

end Bgs.NativeShortBlockRankGuard
