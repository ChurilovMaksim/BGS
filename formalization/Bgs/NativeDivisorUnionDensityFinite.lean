/-
General, kernel-checked combinatorial steps in the density-one primitive
coherence theorem. Analytic errors, prime-density limit and harmonic-product
divergence are not claimed formalized.
-/
import Std

namespace Bgs.NativeDivisorUnionDensityFinite

def admitted (m K t : Nat) : Prop := 2 ≤ t ∧ t ≤ K ∧ t ∣ m

/-- A nonidentity rotation order is admitted by at least one divisor test
if and only if its own order is one such test. This is how repeated tests
are once-counted at an arbitrary cutoff K and arbitrary clock m. -/
theorem unionByOrder (m K q : Nat) (nonid : 2 ≤ q) :
    (∃ t, admitted m K t ∧ q ∣ t) ↔ admitted m K q := by
  constructor
  · rintro ⟨t, ⟨ht, htK, htm⟩, hqt⟩
    have pos : 0 < t := by omega
    exact ⟨nonid, Nat.le_trans (Nat.le_of_dvd pos hqt) htK, Nat.dvd_trans hqt htm⟩
  · intro h
    exact ⟨q,h,Nat.dvd_refl q⟩

/-- The order criterion is insensitive to the representatives of a rotation;
the conclusion is equality of the actual filters, not equality including
multiple witnesses t. -/
theorem maskExtensional {α : Type} (ord : α → Nat) (m K : Nat) :
    ∀ x, (2 ≤ ord x ∧ ∃ t, admitted m K t ∧ ord x ∣ t) ↔ admitted m K (ord x) := by
  intro x
  constructor
  · rintro ⟨hq,h⟩
    exact (unionByOrder m K (ord x) hq).mp h
  · intro h
    exact ⟨h.1,(unionByOrder m K (ord x) h.1).mpr h⟩

def contribution (a : Nat → Nat) (m K p : Nat) : Nat :=
  if 2 ≤ p ∧ p ≤ K ∧ p ∣ m then a p else 0

def subtotal (a : Nat → Nat) (m K : Nat) (ds : List Nat) : Nat :=
  (ds.map (contribution a m K)).sum

theorem memberBound (f : Nat → Nat) (ds : List Nat) (p : Nat) (hp : p ∈ ds) :
    f p ≤ (ds.map f).sum := by
  induction ds with
  | nil => simp at hp
  | cons h t ih =>
    rcases List.mem_cons.mp hp with he | he
    · subst h
      simp
    · have h' := ih he
      simp only [List.map_cons,List.sum_cons]; omega

/-- The arithmetic pedestal is monotone. No such inequality is assumed for
the signed physical partial sum. -/
theorem arithmeticCutoffMonotone (a : Nat → Nat) (m K K' : Nat) (hk : K ≤ K')
    (ds : List Nat) : subtotal a m K ds ≤ subtotal a m K' ds := by
  induction ds with
  | nil => simp [subtotal]
  | cons p xs ih =>
    have hc : contribution a m K p ≤ contribution a m K' p := by
      by_cases h : 2 ≤ p ∧ p ≤ K ∧ p ∣ m
      · have h' : 2 ≤ p ∧ p ≤ K' ∧ p ∣ m := ⟨h.1,Nat.le_trans h.2.1 hk,h.2.2⟩
        simp [contribution,h,h']
      · simp [contribution,h]
    unfold subtotal at ih ⊢
    simp only [List.map_cons,List.sum_cons]
    omega

/-- If the finite arithmetic main term stays ≤R then every admitted prime
with totient exceeding R is avoided. Works for any nonnegative order weights;
for primes the ordinary Euler weight is p-1. -/
theorem smallSubtotalForcesAvoidance (a : Nat → Nat) (m K R p : Nat) (ds : List Nat)
    (hp : p ∈ ds) (lo : 2 ≤ p) (hi : p ≤ K) (large : R < a p)
    (small : subtotal a m K ds ≤ R) : ¬p ∣ m := by
  intro hd
  have hh : 2 ≤ p ∧ p ≤ K ∧ p ∣ m := ⟨lo,hi,hd⟩
  have H := memberBound (contribution a m K) ds p hp
  have exactTerm : contribution a m K p = a p := by simp [contribution,hh]
  rw [exactTerm] at H
  unfold subtotal at small
  omega

end Bgs.NativeDivisorUnionDensityFinite
