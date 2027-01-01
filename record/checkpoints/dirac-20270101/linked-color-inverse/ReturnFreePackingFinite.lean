import Std
/-! Exact finite geometry constituents for the return-free chart construction.
    No assertion about hyperbolic distortion or the measure of bad centers. -/
namespace Bgs.ReturnFreePackingFinite

/-- A time action map is supplied without assuming injectivity, and the
return horizon is any predicate on integer times (in the application 0<|t|≤T). -/
def noReturn {X : Type} (F : Int → X → X) (J : Int → Prop) (A : X → Prop) : Prop :=
  ∀ t, J t → ∀ x, A x → ¬ A (F t x)

theorem subfamily {X : Type} (F : Int → X → X) (J : Int → Prop)
    (A B : X → Prop) (hA : noReturn F J A) (h : ∀ x, B x → A x) :
    noReturn F J B := by
  intro t ht x hx hfx
  exact hA t ht x (h x hx) (h _ hfx)

theorem union_of_pairwise {X I : Type} (F : Int → X → X) (J : Int → Prop)
    (A : I → X → Prop)
    (cross : ∀ i j t, J t → ∀ x, A i x → ¬A j (F t x)) :
    noReturn F J (fun x => ∃ i,A i x) := by
  intro t ht x hx hfx
  rcases hx with ⟨i,hi⟩
  rcases hfx with ⟨j,hj⟩
  exact cross i j t ht x hi hj

theorem no_slide_horizon {X : Type} (F : Int → X → X) (T : Int)
    (A : X → Prop)
    (hA : noReturn F (fun t => t ≠ 0 ∧ -T ≤ t ∧ t ≤ T) A)
    (x : X) (hx : A x) (t : Int) (hlo : -T ≤ t) (hhi : t ≤ T)
    (hfx : A (F t x)) : t = 0 := by
  by_cases ht : t = 0
  · exact ht
  · exact False.elim (hA t ⟨ht,hlo,hhi⟩ x hx hfx)

/-- Greedy conflict removal gives a list of nonoverlapping deletion batches.
Each batch contains its selected center plus conflicts, at most D total. -/
def mass {X : Type} : List (List X) → Nat
  | [] => 0
  | xs::xss => xs.length + mass xss

theorem deletion_bound {X : Type} (D : Nat) (bs : List (List X))
    (h : ∀ xs, xs ∈ bs → xs.length ≤ D) :
    mass bs ≤ bs.length * D := by
  induction bs with
  | nil => simp [mass]
  | cons xs bs ih =>
    have hxs : xs.length ≤ D := h xs (by simp)
    have hbs : ∀ ys, ys ∈ bs → ys.length ≤ D := by
      intro ys hy
      exact h ys (by simp [hy])
    have rest := ih hbs
    simpa [mass,Nat.succ_mul,Nat.add_comm] using Nat.add_le_add hxs rest

theorem coverage_size {X : Type} (bs : List (List X)) :
    mass bs = bs.flatten.length := by
  induction bs with
  | nil => simp [mass]
  | cons xs bs ih => simp [mass,ih]

theorem greedy_count {X : Type} (D : Nat) (population : List X)
    (bs : List (List X)) (cover : population.length ≤ bs.flatten.length)
    (h : ∀ xs, xs ∈ bs → xs.length ≤ D) :
    population.length ≤ bs.length * D := by
  exact Nat.le_trans cover (by rw [←coverage_size]; exact deletion_bound D bs h)

theorem nonzero_deletion_bound {X : Type} (D : Nat) (population : List X)
    (bs : List (List X)) (cover : population.length ≤ bs.flatten.length)
    (h : ∀ xs, xs ∈ bs → xs.length ≤ D) (hne : population.length > 0) :
    bs.length > 0 ∧ D > 0 := by
  have hh := greedy_count D population bs cover h
  have pp : bs.length * D > 0 := by omega
  constructor
  · cases h : bs.length with
    | zero => simp [h] at pp
    | succ k => simp
  · cases h : D with
    | zero => simp [h] at pp
    | succ k => simp
end Bgs.ReturnFreePackingFinite
#print axioms Bgs.ReturnFreePackingFinite.subfamily
#print axioms Bgs.ReturnFreePackingFinite.union_of_pairwise
#print axioms Bgs.ReturnFreePackingFinite.no_slide_horizon
#print axioms Bgs.ReturnFreePackingFinite.deletion_bound
#print axioms Bgs.ReturnFreePackingFinite.coverage_size
#print axioms Bgs.ReturnFreePackingFinite.greedy_count
#print axioms Bgs.ReturnFreePackingFinite.nonzero_deletion_bound
