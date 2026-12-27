import Std
import Std.Tactic

/-! Scoped integer symplectic phase numerator and canonical-even parity.
No dynamical, Gauss, or transcendence formalization. -/
namespace Bgs.NativeScalarDeckSymmetryFinite

def sig (x y u v : Int) : Int := x*v-y*u

theorem endpointPhase (u v a b h k : Int) :
  sig u v (h+u-a) (k+v-b) - sig h k a b =
  sig (u+a) (v+b) h k - sig u v a b := by
  simp [sig, Int.mul_add, Int.mul_sub, Int.add_mul]
  rw [Int.mul_comm v u, Int.mul_comm h b, Int.mul_comm k a]
  omega

theorem oneEvenAliasFinite : ∀ a b : Fin 41,
  ((a.val * (b.val%2)) + (b.val * (a.val%2)) + 41 * (a.val%2)*(b.val%2))%2 = (a.val*b.val)%2 := by decide

#print axioms endpointPhase
#print axioms oneEvenAliasFinite
end Bgs.NativeScalarDeckSymmetryFinite
