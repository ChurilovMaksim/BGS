import Std
/-! Finite constituent class-square arithmetic; no invariant measure or semiclassical formalization. -/
namespace Bgs.NativeInvariantPairDecompositionFinite
/-- The diagonal and off-diagonal terms of one two-charge class expand its square. -/
theorem classSquare (a b : Int) : (a+b)*(a+b)=a*a+b*b+2*a*b := by
  simp only [Int.add_mul,Int.mul_add,Int.mul_assoc,Int.mul_comm b a]
  omega
/-- Positive integer charge squares cost at least one unit. -/
theorem nonzeroCharge (a : Nat) (h : a≠0) : 1≤a*a := by
  have ha : 1≤a := by omega
  calc
    1 ≤ a := ha
    _ = a*1 := by simp
    _ ≤ a*a := Nat.mul_le_mul_left a ha
/-- A nonzero opposite charge pair costs at least two squares. -/
theorem opposites (a : Nat) (h : a≠0) : 2≤a*a+a*a := by
  have h1 := nonzeroCharge a h
  omega
end Bgs.NativeInvariantPairDecompositionFinite
#print axioms Bgs.NativeInvariantPairDecompositionFinite.classSquare
#print axioms Bgs.NativeInvariantPairDecompositionFinite.nonzeroCharge
#print axioms Bgs.NativeInvariantPairDecompositionFinite.opposites
