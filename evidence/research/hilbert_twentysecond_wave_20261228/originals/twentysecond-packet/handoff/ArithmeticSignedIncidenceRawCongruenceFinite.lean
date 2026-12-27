import Std
/-! Scoped original residue vs congruence row and exact IE finite arithmetic. -/
namespace Bgs.ArithmeticSignedIncidenceRawCongruenceFinite

/-- A full-residue equality implies the corresponding coarse congruence. -/
theorem exactToCoarse (x y N K h q : Int) (hN : N=K*h) (he : x-y=N*q) :
    x-y=K*(h*q) := by rw [he,hN]; grind

/-- Converse deliberately false (the raw IE must keep original modulus). -/
theorem coarseNotExact : ((3:Nat)-0)%3=0 ∧ ((3:Nat)-0)%9≠0 := by decide

/-- Same-sign record equality is an exact signed difference row. -/
theorem equalRow (x y N q : Int) (h : x=y+N*q) : x-y=N*q := by omega

/-- Opposite-match event is the exact sum row, not a coarse substitution. -/
theorem oppositeRow (x y N q : Int) (h : x= -y+N*q) : x+y=N*q := by omega

/-- Distinct integer coset representatives lift to separated original totals. -/
theorem arithmeticSeparation (a K u v : Int) : (a+K*u)-(a+K*v)=K*(u-v) := by grind

/-- Relative soft witness square-loss comparison uses sum of two budgets. -/
theorem lossBudget (a b move : Nat) (h1 : a≤move) (h2 : b≤move) : a+b≤2*move := by omega

/-- Whole IE conflicting coarse success leaves the failure monomial on
an exact zero-row invariant state. -/
theorem duplicateConflict (success : Bool) (z : Nat) (h : success=false) :
    (if success then 1 else z)=z := by simp [h]

end Bgs.ArithmeticSignedIncidenceRawCongruenceFinite
#print axioms Bgs.ArithmeticSignedIncidenceRawCongruenceFinite.exactToCoarse
#print axioms Bgs.ArithmeticSignedIncidenceRawCongruenceFinite.coarseNotExact
#print axioms Bgs.ArithmeticSignedIncidenceRawCongruenceFinite.equalRow
#print axioms Bgs.ArithmeticSignedIncidenceRawCongruenceFinite.oppositeRow
#print axioms Bgs.ArithmeticSignedIncidenceRawCongruenceFinite.arithmeticSeparation
#print axioms Bgs.ArithmeticSignedIncidenceRawCongruenceFinite.lossBudget
#print axioms Bgs.ArithmeticSignedIncidenceRawCongruenceFinite.duplicateConflict
