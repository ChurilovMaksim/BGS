import Mathlib.Algebra.BigOperators.Group.List.Basic
import Mathlib.Data.Set.Basic
import Mathlib.Tactic.Group

/-! The exact gap graph of a multiplicative B₃ set and its star cliques.
This does not formalize Newton inversion or the physical B₃ certificates. -/

namespace Bgs.FormFactorReadoutStar

variable {ι G : Type*} [CommGroup G]

/-- Every length-three product determines its multiset of labels. -/
def IsB3 (z : ι → G) : Prop :=
  ∀ i j k l s t, z i * z j * z k = z l * z s * z t →
    ([i, j, k] : List ι).Perm [l, s, t]

/-- Without head/tail cancellation, the coefficient mass on the two
positive labels is two on the left and at most one on the right. -/
theorem match_of_triple_perm {i j k l a b : ι} (hij : i ≠ j) (hkl : k ≠ l)
    (h : ([i,l,b] : List ι).Perm [j,k,a]) : i = k ∨ j = l := by
  classical
  by_contra! hno
  obtain ⟨hik, hjl⟩ := hno
  let w (u : ι) : ℕ := if u = i ∨ u = l then 1 else 0
  have hwj : w j = 0 := by simp [w, hij.symm, hjl]
  have hwk : w k = 0 := by simp [w, hik.symm, hkl]
  have hwa : w a ≤ 1 := by unfold w; split <;> decide
  have hs := (h.map w).sum_eq
  simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil,
    Nat.add_zero, hwj, hwk, Nat.zero_add] at hs
  have hwi : w i = 1 := by simp [w]
  have hwl : w l = 1 := by simp [w]
  omega

/-- Two distinct off-diagonal edges are adjacent exactly when they share
a head or a tail; the arbitrary ambient abelian group may have torsion. -/
theorem adjacency_iff (z : ι → G) (hz : IsB3 z) {i j k l : ι}
    (hij : i ≠ j) (hkl : k ≠ l) (hdiff : (i,j) ≠ (k,l)) :
    (∃ a b, a ≠ b ∧ (z i / z j) / (z k / z l) = z a / z b) ↔
      i = k ∨ j = l := by
  constructor
  · rintro ⟨a,b,_,h⟩
    apply match_of_triple_perm hij hkl
    apply hz i l b j k a
    have hh : (z i * z l) / (z j * z k) = z a / z b := by
      rw [mul_div_mul_comm]
      rw [div_eq_mul_inv (z i / z j) (z k / z l), inv_div] at h
      exact h
    simpa only [mul_comm (z a) (z j * z k)] using (div_eq_div_iff_mul_eq_mul.mp hh)
  · rintro (rfl | rfl)
    · exact ⟨l, j, fun h ↦ hdiff (by simp [h]), div_div_div_cancel_left _ _ _⟩
    · exact ⟨i, k, fun h ↦ hdiff (by simp [h]), div_div_div_cancel_right _ _ _⟩

/-- Any nonempty collection of mutually head- or tail-matching directed
edges is contained in a single head star or a single tail star. -/
theorem clique_star {s : Set (ι × ι)} (hn : s.Nonempty)
    (h : ∀ a ∈ s, ∀ b ∈ s, a.1 = b.1 ∨ a.2 = b.2) :
    (∃ i, ∀ a ∈ s, a.1 = i) ∨ (∃ j, ∀ a ∈ s, a.2 = j) := by
  classical
  obtain ⟨a, ha⟩ := hn
  by_cases hh : ∀ b ∈ s, b.1 = a.1
  · exact Or.inl ⟨a.1, hh⟩
  · push Not at hh
    obtain ⟨b,hb,hb'⟩ := hh
    have hab := (h b hb a ha).resolve_left hb'
    refine Or.inr ⟨a.2, fun c hc ↦ ?_⟩
    rcases h c hc a ha with hca | hca
    · rcases h c hc b hb with hcb | hcb
      · exact (hb' (hcb.symm.trans hca)).elim
      · exact hcb.trans hab
    · exact hca

#print axioms match_of_triple_perm
#print axioms adjacency_iff
#print axioms clique_star

end Bgs.FormFactorReadoutStar
