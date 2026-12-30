import Lean

/-! Finite parity, disjoint supports, and centered coefficient arithmetic only.
The analytic Wiener norm estimate and native infinite trace are not formalized. -/
namespace Bgs.NativeFixedWindowSignedPoissonProfileFinite

theorem evenOddDisjoint (h k : Nat) : 2*h ≠ 2*k+1 := by omega

theorem evenIndexInjective {h k : Nat} (e : 2*h = 2*k) : h = k := by omega

theorem oddIndexInjective {h k : Nat} (e : 2*h+1 = 2*k+1) : h = k := by omega

theorem centeredShift (j s : Int) :
    (j+2-2*s) - (j-2*s) = 2 := by omega

theorem centeredProduct (j k s : Int) :
    j+k-2*s = (j-2*s)+k := by omega

theorem parityDemodulation (h : Nat) : (-1 : Int)^(2*h) = 1 := by
  rw [Int.pow_mul]
  simp [Int.one_pow]

end Bgs.NativeFixedWindowSignedPoissonProfileFinite
#print axioms Bgs.NativeFixedWindowSignedPoissonProfileFinite.evenOddDisjoint
#print axioms Bgs.NativeFixedWindowSignedPoissonProfileFinite.centeredProduct
#print axioms Bgs.NativeFixedWindowSignedPoissonProfileFinite.parityDemodulation
