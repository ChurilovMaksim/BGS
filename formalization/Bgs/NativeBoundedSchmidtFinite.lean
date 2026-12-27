import Std
namespace Bgs.NativeBoundedSchmidtFinite

def L (x y : Int) : Int × Int := (3*x-4*y, -2*x+3*y)
def B (x y : Int) : Int × Int := (3*x+4*y, 2*x+3*y)

theorem inversePairFinite : ∀ a b : Fin 16,
  B (L a.val b.val).1 (L a.val b.val).2 = (Int.ofNat a.val, Int.ofNat b.val) := by decide

theorem squareClockMarginFinite : ∀ t : Fin 64,
  t.val * t.val * (t.val*t.val) = t.val^4 := by decide

#print axioms inversePairFinite
#print axioms squareClockMarginFinite
end Bgs.NativeBoundedSchmidtFinite
