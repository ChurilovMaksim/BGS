import Lean

/-! Exact group-action coset principle for offsets (not limited to a generic array),
and finite sum localization after any record-preserving signed reweighting.
No large-N or analytic claim is asserted here. -/
namespace Bgs.NativeAllModularOffsetObstructionFinite

-- If shift h moves G to F, every translated successful offset is a stabilizer of F.
-- Written in a semigroup action; cyclic-group subtraction is not needed in this form.
theorem translateIff {P X : Type} (mul : P → P → P) (act : P → X → X)
    (action : ∀ a b x, act (mul a b) x = act a (act b x))
    (h t : P) (F G : X) (success : act h G = F) :
    (act (mul t h) G = F) ↔ (act t F = F) := by
  rw [action,success]

theorem commonTranslate {P X : Type} (mul : P → P → P) (inv : P → P)
    (act : P → X → X) (action : ∀ a b x, act (mul a b) x=act a (act b x))
    (undo : ∀ a x, act (inv a) (act a x)=x)
    (a b : P) (F G : X) (ha : act a G=F) (hb : act b G=F) :
    act (mul b (inv a)) F=F := by
  rw [action,←ha,undo,hb,ha]

def allWeight (xs : List (Bool×Int×Int)) : Int :=
  xs.foldr (fun x z => x.2.1-x.2.2+z) 0
def unlockedWeight (xs : List (Bool×Int×Int)) : Int :=
  xs.foldr (fun x z => if x.1 then z else x.2.1-x.2.2+z) 0

theorem lockedGauge (xs : List (Bool×Int×Int))
    (h : ∀ x ∈ xs, x.1=true → x.2.1=x.2.2) : allWeight xs=unlockedWeight xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have ht:=ih (fun z hz => h z (by simp [hz]))
    change x.2.1-x.2.2+allWeight xs=(if x.1 then unlockedWeight xs else x.2.1-x.2.2+unlockedWeight xs)
    rw [ht]
    by_cases h₀ : x.1=true
    · simp [h₀,h x (by simp) h₀]
    · simp [h₀]

theorem costProduct (a b c d : Nat) (hab : a≤b) (hcd : c≤d) : a*c≤b*d :=
  Nat.mul_le_mul hab hcd

end Bgs.NativeAllModularOffsetObstructionFinite
#print axioms Bgs.NativeAllModularOffsetObstructionFinite.translateIff
#print axioms Bgs.NativeAllModularOffsetObstructionFinite.commonTranslate
#print axioms Bgs.NativeAllModularOffsetObstructionFinite.lockedGauge
