import Lean

/-! Finite algebraic kernels. No proof of analytic LW, monitored norm
nonvanishing or dimension-uniform gap is formalized here. -/
namespace Bgs.NativeRankLinearHeisenbergApertureFinite

/-- Entries of the fifth-power lift. -/
theorem fifthLift : (3363:Nat)=1+41*82 ∧ 4756=41*116 ∧ 2378=41*58 := by decide
/-- Lift matrix determinant is nonzero modulo 41. -/
theorem liftInvertible : ((82*82-116*58 : Int) % 41) ≠ 0 := by decide
/-- Finite primitive orbit count per valuation class. -/
theorem primitiveCount (a : Nat) : (41^2-1)*a=(5*336)*a := by rfl

def orbitCount : Nat → Nat
  | 0 => 1
  | n+1 => orbitCount n + 336 * 41^n

/-- Rank identity without rational or Euclidean division. -/
theorem apertureRank (n : Nat) : 5*orbitCount n + 37 = 42*41^n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [orbitCount, Nat.pow_succ]
    omega

/-- Doubly-counted selected orbit representatives use exactly linear rank. -/
theorem rankLinear (n d : Nat) (h : 5*d+37=42*n) : 5*d≤42*n := by omega

/-- An orbit Gram diagonal with at least one hit is positive. -/
theorem hitPositive (hits : Nat) (h : 1≤hits) : 0 < hits := by omega

/-- Telescope bound at the contracted horizon. -/
theorem telescopeContradiction (gap e bound : Rat) (hg : 0<gap)
    (he : e≤gap/2) (hb : bound≤1-gap) : bound+e<1 := by grind

/-- Dimension count: rank excess implies existence of a kernel direction. -/
theorem rankExcess (r d ker : Nat) (h : r≤d+ker) (he : d<r) : 0<ker := by omega

#print axioms fifthLift
#print axioms liftInvertible
#print axioms primitiveCount
#print axioms apertureRank
#print axioms rankLinear
#print axioms hitPositive
#print axioms telescopeContradiction
#print axioms rankExcess
end Bgs.NativeRankLinearHeisenbergApertureFinite
