import Std
import Std.Tactic

/-! Scoped arithmetic in the normalized Hilbert--Schmidt charged coset
estimate. Does not formalize representations, Fourier projections or dynamics. -/
namespace Bgs.NativeChargedCosetFinite

theorem cosetExponent (n s t : Nat) : min n (s+t) - (s-t) ≤ 2*t := by omega

theorem cosetSquaredExponent (n s t : Nat) : 2 * min n (s+t) - 2 * (s-t) ≤ 4*t := by omega

def solCount (m k b : Nat) : Nat :=
  ((List.range m).filter fun x => (k*x)%m == b%m).length

theorem mod27Charge3 : ∀ b : Fin 27,
  solCount 27 3 b.val = (if b.val % 3 == 0 then 3 else 0) := by decide

theorem mod27Charge9 : ∀ b : Fin 27,
  solCount 27 9 b.val = (if b.val % 9 == 0 then 9 else 0) := by decide

#print axioms cosetExponent
#print axioms cosetSquaredExponent
#print axioms mod27Charge3
#print axioms mod27Charge9
end Bgs.NativeChargedCosetFinite
