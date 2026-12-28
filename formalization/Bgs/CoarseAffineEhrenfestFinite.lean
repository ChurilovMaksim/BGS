import Std

/-! Finite algebraic kernels for the coarse affine short-window obstruction.
The Weyl skew-generator/Sobolev estimate and physical permutation-space
identification remain analytic inputs, not claimed formalized here. -/
namespace Bgs.CoarseAffineEhrenfestFinite

/-- Integer representatives have the usual length triangle bound; the
shortest modular representative can only be shorter. -/
theorem representativeTriangle (x y : Int) : (x+y).natAbs≤x.natAbs+y.natAbs :=
  Int.natAbs_add_le x y

/-- A fixed Weyl shift gives a bounded ratio between positive weights,
expressed before raising to a chosen fixed power. -/
theorem weightRatio (a b l : Nat) (ha : 1≤a) (hb : b≤a+l) :
    b≤a*(1+l) := by
  have t : l ≤ a*l := by simpa using Nat.mul_le_mul_right l ha
  rw [Nat.mul_add, Nat.mul_one]
  exact Nat.le_trans hb (Nat.add_le_add_left t a)

/-- Sequential errors can be budgeted additively without multiplying
previous errors by the number of paths. -/
theorem sequentialBudget (err prev miss bound : Rat) (h : err≤prev+miss)
    (hp : prev≤bound) : err≤bound+miss := by grind

/-- A nonzero cycle length below the primitive root order cannot be
zero modulo the order. The character sum is then zero by finite Fourier
orthogonality. -/
theorem properCycle (N l : Nat) (hlt : l<N) (hpos : 0<l) : l%N≠0 := by
  rw [Nat.mod_eq_of_lt hlt]
  omega

/-- Unit normalization and a norm displacement bound yield the claimed
linear survival estimate (after writing the norm triangle premise). -/
theorem survivor (norm loss : Rat) (h : 1≤norm+loss) : 1-loss≤norm := by grind

end Bgs.CoarseAffineEhrenfestFinite
#print axioms Bgs.CoarseAffineEhrenfestFinite.representativeTriangle
#print axioms Bgs.CoarseAffineEhrenfestFinite.weightRatio
#print axioms Bgs.CoarseAffineEhrenfestFinite.sequentialBudget
#print axioms Bgs.CoarseAffineEhrenfestFinite.properCycle
#print axioms Bgs.CoarseAffineEhrenfestFinite.survivor
