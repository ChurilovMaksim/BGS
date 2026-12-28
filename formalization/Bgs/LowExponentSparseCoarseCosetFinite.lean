import Std

/-! Finite algebra/counting controls only; no native asymptotic W6 statement. -/
namespace Bgs.LowExponentSparseCoarseCosetFinite

/-- Multiplication by R kills the fixed low-exponent slack before applying
other period annihilators; purely integer relation. -/
theorem killLowExponent (a b k R : Int) (h : a=b+k) (hk : R*k=0) :
    R*a=R*b := by rw [h,Int.mul_add,hk,Int.add_zero]

/-- Clearing a scalar R in two toral coordinates contributes R² to determinant. -/
theorem scalarDeterminant (a b c d R : Int) :
    (R*a)*(R*d)-(R*b)*(R*c) = R*R*(a*d-b*c) := by
  rw [Int.mul_sub]
  congr 1 <;> ac_rfl

/-- Finite quotient-kernel enumeration factors through image intersection. -/
theorem quotientKernel (k i n t : Nat) (h : n=k*i) : t*n=t*k*i := by rw [h,Nat.mul_assoc]

/-- Multiplying two independent determinant/cardinality upper bounds. -/
theorem cardinalMargin (n R k B : Nat) (hn : n≤R) (hk : k≤B) : n*k≤R*B :=
  Nat.mul_le_mul hn hk

/-- If p zero fused pairs are removed, the residual rank-free normalized
clock gain still includes N^{-p}. -/
theorem residualPower (s p q u : Int) (hs : s=u+2*p) (hp : 0≤p) (hq : 1≤q) :
    p+q+(u-2*q)-s≤-1 := by omega

end Bgs.LowExponentSparseCoarseCosetFinite
#print axioms Bgs.LowExponentSparseCoarseCosetFinite.killLowExponent
#print axioms Bgs.LowExponentSparseCoarseCosetFinite.scalarDeterminant
#print axioms Bgs.LowExponentSparseCoarseCosetFinite.quotientKernel
#print axioms Bgs.LowExponentSparseCoarseCosetFinite.cardinalMargin
#print axioms Bgs.LowExponentSparseCoarseCosetFinite.residualPower
