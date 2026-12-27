import Lean

/-! Finite rational guards only: two-branch stationary variance, fixed-error
transfer across the correctly shifted clock, and scalar exterior rank
arithmetic. No infinite-memory operator or native comparison is formalized. -/
namespace Bgs.ParryWordTaperedFinite

/-- Scalar two-predecessor identity underlying contraction; exact in each
real coordinate after a branch's unitary has been applied. -/
theorem parry_variance (p q x y : Rat) (h : p+q=1) :
    p*x*x+q*y*y-(p*x+q*y)*(p*x+q*y)=p*q*(x-y)*(x-y) := by
  have hh : q=1-p := by grind
  rw [hh]
  grind

/-- Once a comparison accuracy has been selected, there is fixed slack at
the logarithmically shifted block. -/
theorem fixed_threshold (word physical err : Rat)
    (hd : physical ≤ 1/2) (he : err < 1/6) (hw : word ≤ physical+err) :
    word<2/3 := by grind

theorem burn_indices (m b : Nat) : m≤m+2*b := by omega

/-- Given 2q proposed algebraic modes, at least q factors in their
exterior product are outside a top-q exceptional rank. -/
theorem exterior_count (q d : Nat) (hd : 2*q≤d) : q≤d-q := by omega

#print axioms parry_variance
#print axioms fixed_threshold
#print axioms burn_indices
#print axioms exterior_count
end Bgs.ParryWordTaperedFinite
