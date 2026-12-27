import Std
namespace Bgs.NativeProjectiveAnchorFinite

theorem latticeWord : (7 : Int) - 3 * 2 = 1 ∧ (-3 : Int) * 3 + 9 = 0 := by decide

theorem halfCharacterFinite : ∀ a b : Fin 41,
  ((2*a.val+2*b.val)%41 = 0 ∧ (2*a.val+4*b.val)%41 = 0) →
       (2*a.val)%41 = 0 ∧ (2*b.val)%41 = 0 := by decide

#print axioms latticeWord
#print axioms halfCharacterFinite
end Bgs.NativeProjectiveAnchorFinite
