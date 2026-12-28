import Std

/-! Finite algebraic kernels of quotient-coset cancellation. The finite
character-extension theorem, native W6 analysis and full toral kernel
cardinality are not formalized by these integer identities. -/
namespace Bgs.NativeQuotientOffsetNetworkFinite

/-- A common exact index counts over equally sized restriction fibres. -/
theorem index_product (image fibres index total : Nat)
    (h : total = image*index) : total*fibres = image*(index*fibres) := by
  rw [h, Nat.mul_assoc]

/-- Clearing denominators, restriction to a subset of index k costs at
most k on positive sums. The sum comparison is the only positivity input. -/
theorem subsidiary_average (whole part d k : Nat) (h : part ≤ whole) :
    (d*k)*part ≤ d*(k*whole) := by
  simpa [Nat.mul_assoc] using Nat.mul_le_mul_left (d*k) h

/-- Killing hidden affine contributions leaves the same visible fibre. -/
theorem kill_hidden (lhs rhs hidden : Int) (h : lhs = rhs+hidden)
    (hh : hidden = 0) : lhs = rhs := by omega

/-- Restricting the hidden coordinate to a kernel in each projection
multiplies the corresponding cardinal bounds. -/
theorem card_product_bound (a b A B : Nat) (ha : a ≤ A) (hb : b ≤ B) :
    a*b ≤ A*B := Nat.mul_le_mul ha hb

/-- A retained visible isolate absorbs one intersection cost for every
hidden slot, after rational denominator clearing. -/
theorem isolated_margin (u a h : Int)
    (hbudget : 4*u*(h+1) ≤ a) : 4*(u + u*h) - 2*a ≤ -a := by
  rw [Int.mul_assoc, Int.mul_add, Int.mul_one, Int.add_comm (u*h) u] at hbudget
  omega

/-- Every graph component has at least two vertices: floor(s/2) bound. -/
theorem component_count (s c : Nat) (hc : 2*c ≤ s) : c ≤ s/2 := by omega

end Bgs.NativeQuotientOffsetNetworkFinite
#print axioms Bgs.NativeQuotientOffsetNetworkFinite.index_product
#print axioms Bgs.NativeQuotientOffsetNetworkFinite.subsidiary_average
#print axioms Bgs.NativeQuotientOffsetNetworkFinite.kill_hidden
#print axioms Bgs.NativeQuotientOffsetNetworkFinite.card_product_bound
#print axioms Bgs.NativeQuotientOffsetNetworkFinite.isolated_margin
#print axioms Bgs.NativeQuotientOffsetNetworkFinite.component_count
