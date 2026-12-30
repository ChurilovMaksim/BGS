import Lean

/-! Finite algebra used in the occupation-entropy proof; no analytical entropy theorem or
complex Schur existence is assumed to be formalized here. -/
namespace Bgs.NativeFixedKickSignedOccupationEntropy

theorem flagLeakage {V : Type} (sub : V → V → V) (z : V) (outside q w : V → V)
    (linear : ∀ x y, outside (sub x y) = sub (outside x) (outside y))
    (subZero : ∀ x, sub x z = x) (x : V) (invariant : outside (w x) = z) :
    outside (q x) = outside (sub (q x) (w x)) := by
  rw [linear, invariant, subZero]

theorem compressedGram {V E S : Type} (inc : E → V) (wp : E → E) (w : V → V)
    (gram right : V → V → S) (inter : ∀ a, inc (wp a) = w (inc a))
    (identity : ∀ a b, gram (w a) (w b) = right a b) (x y : E) :
    gram (inc (wp x)) (inc (wp y)) = right (inc x) (inc y) := by
  rw [inter, inter, identity]

def totals (xs : List Int) : Int := xs.foldr (fun a z => a+z) 0
def floors (t : Int) (xs : List Int) : Int := xs.foldr (fun _ z => t+z) 0

theorem orderedFlagFloor (t : Int) (xs : List Int) (member : ∀ a ∈ xs, t ≤ a) :
    floors t xs ≤ totals xs := by
  induction xs with
  | nil => exact Int.le_refl 0
  | cons a xs ih =>
    have h₁ := member a (by simp)
    have h₂ := ih (fun z hz => member z (by simp [hz]))
    change t + floors t xs ≤ a + totals xs
    omega

theorem localDual (p l target x e : Int) (base : p-l ≤ target+e)
    (neighbourhood : l ≤ x) : p-x ≤ target+e := by omega

theorem lossInCanonicalSum (before after : Int) (bound : before < 1)
    (normalization : after ≤ before-1) : after < 0 := by omega

theorem quarterGrid (n j : Int) (h : 4*n ∣ 4*j) : n ∣ j := by
  obtain ⟨t,ht⟩ := h
  refine ⟨t,?_⟩
  rw [Int.mul_assoc] at ht
  omega

end Bgs.NativeFixedKickSignedOccupationEntropy
#print axioms Bgs.NativeFixedKickSignedOccupationEntropy.flagLeakage
#print axioms Bgs.NativeFixedKickSignedOccupationEntropy.compressedGram
#print axioms Bgs.NativeFixedKickSignedOccupationEntropy.orderedFlagFloor
#print axioms Bgs.NativeFixedKickSignedOccupationEntropy.localDual
#print axioms Bgs.NativeFixedKickSignedOccupationEntropy.lossInCanonicalSum
#print axioms Bgs.NativeFixedKickSignedOccupationEntropy.quarterGrid
