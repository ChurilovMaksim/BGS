import Std
/-! Narrow signed orientation, loss and row-center cardinality kernels. -/
namespace Bgs.NativeExplicitStretchedLogSignedRowRawCongruenceFinite

theorem orientedPower (eps : Int) (j : Nat) :
    eps^j * eps = eps^(j+1) := by rw [Int.pow_succ]

/-- Even cosine filter interchanges the two signed slices under reversal. -/
theorem evenFilterLabels (k q : Int) :
    (-k+q = -(k-q)) ∧ (-k-q = -(k+q)) := by omega

/-- Exact witness sum-of-squares loss budget. -/
theorem witnessLossSOS (x y z : Int) :
    8*(x*x+y*y+z*z)-((x+y)*(x+y)+(x+2*y+z)*(x+2*y+z)) =
      (x-y)*(x-y)+(2*x-y)*(2*x-y)+(x-z)*(x-z)+(y-2*z)*(y-2*z)+2*z*z := by grind

/-- Every arithmetic row residue class has h labels and K classes;
independent label choices across dates count exactly, without path weights. -/
theorem rowCalendarFactorization (N K h d : Nat) (hN : N=K*h) :
    N^d=K^d*h^d := by rw [hN, Nat.mul_pow]

/-- The weaker row gap budget replaces the older denominator uniformly. -/
theorem witnessBudget (L old K : Nat) (h : old≤K^10) :
    L+old≤L+K^10 := by omega

/-- At most one all-zero target pedestal for two distinct exact centers. -/
theorem disjointZeroCenter (a b : Int) (hab : a≠b) :
    (if a=0 then (1:Nat) else 0)+(if b=0 then (1:Nat) else 0)≤1 := by
  by_cases ha : a=0 <;> by_cases hb : b=0 <;> simp [ha,hb] at *

/-- Log ratio numerator is n-m, not the ordinary cardinal fraction. -/
theorem logCalendarExponent (n m d : Nat) (h : m≤n) :
    (n-m)*d+m*d=n*d := by
  rw [← Nat.add_mul, Nat.sub_add_cancel h]

end Bgs.NativeExplicitStretchedLogSignedRowRawCongruenceFinite
#print axioms Bgs.NativeExplicitStretchedLogSignedRowRawCongruenceFinite.orientedPower
#print axioms Bgs.NativeExplicitStretchedLogSignedRowRawCongruenceFinite.evenFilterLabels
#print axioms Bgs.NativeExplicitStretchedLogSignedRowRawCongruenceFinite.witnessLossSOS
#print axioms Bgs.NativeExplicitStretchedLogSignedRowRawCongruenceFinite.rowCalendarFactorization
#print axioms Bgs.NativeExplicitStretchedLogSignedRowRawCongruenceFinite.witnessBudget
#print axioms Bgs.NativeExplicitStretchedLogSignedRowRawCongruenceFinite.disjointZeroCenter
#print axioms Bgs.NativeExplicitStretchedLogSignedRowRawCongruenceFinite.logCalendarExponent
