/-
Finite, general algebra/logic kernels for cyclic force codes; no analytic gap,
large-N claim or identification of the spectral limit is formalized here.
-/
import Std

namespace Bgs.NativeCyclicForceCodesFinite

/-- The extra row fixing each pair, together with a nonzero old column, splits
all doubled slots; old columns need not be distinct. `true` is its first side. -/
def doubleColumn {ι α : Type} (a : ι → α) (z : α) (s : Bool × ι) : ι × α :=
  (s.2, if s.1 then a s.2 else z)

theorem doubledColumnsInjective {ι α : Type} (a : ι → α) (z : α)
    (hn : ∀ i, a i ≠ z) (s t : Bool × ι)
    (h : doubleColumn a z s = doubleColumn a z t) : s = t := by
  obtain ⟨b,i⟩ := s
  obtain ⟨c,j⟩ := t
  have hij : i = j := congrArg Prod.fst h
  subst j
  cases b <;> cases c
  · rfl
  · have hh : z = a i := congrArg Prod.snd h
    exact False.elim (hn i hh.symm)
  · have hh : a i = z := congrArg Prod.snd h
    exact False.elim (hn i hh)
  · rfl

/-- The no-zero-old-column condition is necessary for this double-column construction. -/
theorem zeroColumnCollision {ι α : Type} (a : ι → α) (z : α) (i : ι)
    (h : a i = z) : doubleColumn a z (true,i) = doubleColumn a z (false,i) := by
  simp [doubleColumn,h]

/-- A map commuting with the successor on an orbit commutes with every iterate. -/
def iter {α : Type} (T : α → α) : Nat → α → α
  | 0, x => x
  | n+1, x => T (iter T n x)

theorem commutationAllIterates {α : Type} (T f : α → α)
    (h : ∀ x, f (T x) = T (f x)) (x : α) (n : Nat) :
    f (iter T n x) = iter T n (f x) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [iter, h, ih]

theorem iterAdd {α : Type} (T : α → α) (i j : Nat) (x : α) :
    iter T (i+j) x = iter T j (iter T i x) := by
  induction j with
  | zero => rfl
  | succ j ih => exact congrArg T ih

/-- Every endomorphism commuting with a single transitive cycle is a rotation.
This needs neither bijectivity of the endomorphism nor finite search. -/
theorem centralizerIsRotations {α : Type} (T f : α → α) (x₀ : α)
    (trans : ∀ x, ∃ n, x = iter T n x₀) (h : ∀ x, f (T x) = T (f x)) :
    ∃ r, ∀ x, f x = iter T r x := by
  obtain ⟨r, hr⟩ := trans (f x₀)
  refine ⟨r, ?_⟩
  intro x
  obtain ⟨j,rfl⟩ := trans x
  rw [commutationAllIterates T f h, hr, ← iterAdd, Nat.add_comm, iterAdd]

/-- The filter-coset lift is exact for any commuting endomorphisms; no field
or residue inverses are used. -/
theorem forceLift {α : Type} (A L : α → α) (comm : ∀ x, A (L x) = L (A x))
    (d b : α) : A (L d) = b ↔ ∃ z, A d = z ∧ L z = b := by
  constructor
  · intro h; exact ⟨A d, rfl, (comm d).symm.trans h⟩
  · rintro ⟨z,rfl,hz⟩; exact (comm d).trans hz

/-- Explicit divisor test on k=12: independent enumeration of the primitive
(nonidentity-rotation) exact Boolean order strata; ordered q=2,3,4,6,12. -/
def atom (q r : Nat) : Bool := [1,2,3,4,6,12].all fun s =>
  decide (r % (12/s) = 0) == decide (s % q = 0)
theorem twelveOrderAtoms :
    ([2,3,4,6,12].map fun q => ((List.range 12).filter (fun r => r ≠ 0 && atom q r)).length)
       = [1,2,2,2,4] := by decide

end Bgs.NativeCyclicForceCodesFinite
