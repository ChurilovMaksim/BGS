import Std

/-! Logical kernels for dependent wall-character ordered-pair action and
homometric full-star inference; actual toric analytic inputs and monodromy
continuation remain in the mathematical proof. -/
namespace Bgs.OrderedGapWall
set_option maxHeartbeats 0

/-- Two distinct nontrivial order-two characters permit a flip of the first
while fixing the second, even without independent higher-order characters. -/
theorem pair_flip {G : Type} (mul : G → G → G) (a b : G → Bool)
    (ha : ∀ x y, a (mul x y) = (a x ^^ a y))
    (hb : ∀ x y, b (mul x y) = (b x ^^ b y))
    (hna : ∃ x, a x = true) (hneq : ∃ y, a y ≠ b y) :
    ∃ z, a z = true ∧ b z = false := by
  obtain ⟨x,hx⟩ := hna
  obtain ⟨y,hy⟩ := hneq
  cases hbx : b x with
  | false => exact ⟨x,hx,hbx⟩
  | true =>
    cases hay : a y <;> cases hby : b y
    · exact False.elim (hy (hay.trans hby.symm))
    · exact ⟨mul x y, by simp [ha,hb,hx,hbx,hay,hby]⟩
    · exact ⟨y,hay,hby⟩
    · exact False.elim (hy (hay.trans hby.symm))

/-- Edges pairwise sharing a first or second endpoint form a first-endpoint
star if two of them share the first but differ in the second. -/
theorem first_star {ι α : Type} (f g : ι → α)
    (h : ∀ u v, f u = f v ∨ g u = g v)
    (u v : ι) (hf : f u = f v) (hg : g u ≠ g v) :
    ∀ w, f w = f u := by
  intro w
  classical
  by_cases hw : f w = f u
  · exact hw
  · have hwv : f w ≠ f v := fun q => hw (q.trans hf.symm)
    have hgu := (h w u).resolve_left hw
    have hgv := (h w v).resolve_left hwv
    exact False.elim (hg (hgu.symm.trans hgv))

/-- Rational quotient of two charge-differences: finite signed support guard. -/
def labels : List Nat := [1,2,71,72,97,98,127,128]
def signedResidues : List Nat :=
  labels.flatMap fun j => [j%41,(41-j%41)%41]

theorem support_guard : signedResidues.Nodup ∧ signedResidues.length*2 < 41 := by decide

end Bgs.OrderedGapWall
#print axioms Bgs.OrderedGapWall.pair_flip
#print axioms Bgs.OrderedGapWall.first_star
#print axioms Bgs.OrderedGapWall.support_guard
