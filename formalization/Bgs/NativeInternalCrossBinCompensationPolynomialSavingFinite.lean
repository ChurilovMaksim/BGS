import Lean

/-! Finite grid scale identities; not the physical mixing or analytic rates. -/
namespace Bgs.NativeInternalCrossBinCompensationPolynomialSavingFinite

theorem gridBoundaryScale (Q k : Nat) :
    Q^k * Q = Q^(k+1) := by
  exact (Nat.pow_succ Q k).symm

theorem cubicGridScale (Q : Nat) : Q^2 * Q = Q^3 := by
  exact gridBoundaryScale Q 2

theorem positiveGridBlock (d Q : Nat) (hQ : 0 < Q) (hd : Q ≤ d) :
    0 < d/Q := by
  exact Nat.div_pos hd hQ

theorem splitRootWeight (d M : Nat) (hd : 0 < d) :
    d*M < d*(M+1) := by
  exact Nat.mul_lt_mul_of_pos_left (by omega) hd

end Bgs.NativeInternalCrossBinCompensationPolynomialSavingFinite
#print axioms Bgs.NativeInternalCrossBinCompensationPolynomialSavingFinite.gridBoundaryScale
#print axioms Bgs.NativeInternalCrossBinCompensationPolynomialSavingFinite.positiveGridBlock
