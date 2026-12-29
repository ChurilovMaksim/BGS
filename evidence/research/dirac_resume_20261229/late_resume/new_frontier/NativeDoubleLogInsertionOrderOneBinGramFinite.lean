import Lean

/-! Finite doubled-duration rounding/order-one scale identities only. -/
namespace Bgs.NativeDoubleLogInsertionOrderOneBinGramFinite

theorem doubledScale (N L q b : Nat) (hq : 0 < q)
    (h1 : N^2 ≤ L) (h2 : L < q*N^2) :
    N^2*q^b ≤ L*q^b ∧ L*q^b < (q*N^2)*q^b := by
  constructor
  · exact Nat.mul_le_mul_right (q^b) h1
  · exact Nat.mul_lt_mul_of_pos_right h2 (Nat.pow_pos hq)

theorem durationBalance (m d k r : Nat) (h : m=d+k*r) :
    m-k*r=d := by omega

theorem squaredSiteScale (N k : Nat) : N^(2*k)=(N^2)^k := by
    exact Nat.pow_mul N 2 k

end Bgs.NativeDoubleLogInsertionOrderOneBinGramFinite
#print axioms Bgs.NativeDoubleLogInsertionOrderOneBinGramFinite.doubledScale
#print axioms Bgs.NativeDoubleLogInsertionOrderOneBinGramFinite.squaredSiteScale
