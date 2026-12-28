import Lean

/-! Exact finite ingredients only: dense correlation mass and scalar
cancellation. Trace and asymptotic norm theorems are not formalized. -/
namespace Bgs.NativeFullHistorySignedAutocorrelationFinite

def total : List Rat → Rat
  | [] => 0
  | a::s => a+total s

def squareTotal : List Rat → Rat
  | [] => 0
  | a::s => a*a+squareTotal s

/-- A positive square mass and an individual upper bound force dense
absolute mass. -/
theorem squareBound (M : Rat) (s : List Rat)
    (h : ∀ a ∈ s, 0≤a ∧ a≤M) :
    squareTotal s≤M*total s := by
  induction s with
  | nil => simp [squareTotal,total] <;> grind
  | cons a t ih =>
    have ha := h a (by simp)
    have ht : ∀ b ∈ t, 0≤b ∧ b≤M := by
      intro b hb
      exact h b (by simp [hb])
    have hh := ih ht
    have hm : 0≤a*(M-a) := Rat.mul_nonneg ha.1 (by grind)
    simp [squareTotal,total]
    grind

theorem centeredProduct (a b c d : Rat) :
    (a+b)*(c+d)=a*c+a*d+b*c+b*d := by grind

/-- Closing a pair character at offset -d determines the second label. -/
theorem offsetPair (w d : Rat) : w+(-w-d) = -d := by grind

end Bgs.NativeFullHistorySignedAutocorrelationFinite
