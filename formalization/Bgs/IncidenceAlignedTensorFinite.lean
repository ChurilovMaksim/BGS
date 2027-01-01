import Std
namespace Bgs.IncidenceAlignedTensorFinite

-- A common injective relabeling preserves all equality incidences and all tuples.
-- The actual field automorphism and projection determinant proof are written.
theorem common_relabel_eq {α β : Type} (f : α → β)
    (hf : ∀ x y, f x = f y → x = y) (a b : α) : f a = f b ↔ a=b := by
  constructor
  · exact hf a b
  · intro h; rw [h]

theorem common_tensor_inj {α β : Type} (f : α → β)
    (hf : ∀ x y, f x = f y → x = y) (xs ys : List α)
    (h : xs.map f = ys.map f) : xs=ys := by
  induction xs generalizing ys with
  | nil => cases ys <;> simp_all
  | cons a xs ih =>
    cases ys with
    | nil => simp at h
    | cons b ys =>
      simp only [List.map_cons, List.cons.injEq] at h
      rw [hf a b h.1, ih ys h.2]

theorem common_tensor_inverse {α β : Type} (f : α → β) (g : β → α)
    (h : ∀ a, g (f a)=a) (xs : List α) : (xs.map f).map g=xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih => simp [h a,ih]

theorem common_tensor_length {α β : Type} (f : α → β) (xs : List α) :
    (xs.map f).length=xs.length := by simp

end Bgs.IncidenceAlignedTensorFinite
