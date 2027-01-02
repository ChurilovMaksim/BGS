import Std
namespace LocalizedContactFilterFiniteStd

def geom (c : Rat) : Nat → Rat
  | 0 => 0
  | n+1 => geom c n + c^n

theorem exact_contact_base (z₁ z₂ w₁ w₂ : Rat)
    (h₁ : z₁ * w₁ = 1) (h₂ : z₂ * w₂ = 1) :
    let c : Rat := 1/2 + (z₁+w₁+z₂+w₂)/8
    1-c = ((z₁-1)*(w₁-1)+(z₂-1)*(w₂-1))/8 := by
  grind

theorem geometric_factor (c : Rat) (L : Nat) :
    (1-c) * geom c L = 1-c^L := by
  induction L with
  | zero => simp [geom, Rat.sub_self]
  | succ L ih =>
    simp [geom, Rat.pow_succ]
    grind

theorem exact_contact_power (z₁ z₂ w₁ w₂ : Rat) (L : Nat)
    (h₁ : z₁*w₁=1) (h₂ : z₂*w₂=1) :
    let c : Rat := 1/2 + (z₁+w₁+z₂+w₂)/8
    1-c^L = (z₁-1)*((w₁-1)/8*geom c L)+(z₂-1)*((w₂-1)/8*geom c L) := by
  have h := geometric_factor (1/2+(z₁+w₁+z₂+w₂)/8) L
  have hb := exact_contact_base z₁ z₂ w₁ w₂ h₁ h₂
  dsimp at hb ⊢
  grind

#print axioms exact_contact_base
#print axioms geometric_factor
#print axioms exact_contact_power
end LocalizedContactFilterFiniteStd
