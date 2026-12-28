import Lean

/-! BGS-TRACE-2006: exact finite algebra used by the single-unitary
bistochastic echo concentration proof. This does not formalize Haar
integration, the native short trace bound, or an asymptotic BGS theorem. -/
namespace Bgs.NativeShortClosedEchoPairFinite

/-- Cleared covariance numerator over an arbitrary weighted list of
row/column match indicators. For two masks this is evaluated over the
list of their Cartesian pairs; coefficients may be signed. -/
theorem maskCovExpansion (n : Rat) (z : List (Rat × Rat × Rat)) :
    (z.map (fun x => x.1*(n*x.2.1-1)*(n*x.2.2-1))).sum =
    n*n*(z.map (fun x => x.1*x.2.1*x.2.2)).sum -
      n*((z.map (fun x => x.1*x.2.1)).sum+(z.map (fun x => x.1*x.2.2)).sum) +
      (z.map (fun x => x.1)).sum := by
  induction z with
  | nil => simp <;> grind
  | cons a t ih =>
    simp only [List.map_cons, List.sum_cons]
    rw [ih]
    grind

/-- The diagonal covariance pattern propagates from twice-centering,
after clearing the common denominator. -/
theorem rowAndColumnCollision (n : Rat) :
    (n-1)*(n-1)+(n-1)*(-(n-1))=0 ∧
    -(n-1)+(n-1)*1=0 := by grind

/-- Normalized derivative recursion bounds the pth moment root by 2p. -/
theorem momentRootCap (m p : Rat) (hm : 0 ≤ m) (hp : 2 ≤ p)
    (h : m*m ≤ 2*(p-1)*(1+m)) : m ≤ 2*p := by
  by_cases hle : m ≤ 2*p
  · exact hle
  · have hd : 0 ≤ m-2*p := by grind
    have hu : 0 ≤ m+2 := by grind
    have hv := Rat.mul_le_mul_of_nonneg_right hd hu
    grind

/-- Hilbert--Schmidt transport to the squared readout really costs no
unknown mean term: the row/column drift cancels identically. -/
theorem balancedRowShift (n s a b c d : Rat) :
    ((a+s)+(d+n)) - ((b+s)+(c+n)) = a+d-b-c := by grind

/-- In dimension two an exact Haar entry-square column is (x,1-x);
the total mask coefficient is its unique doubly centered contrast. -/
theorem twoStateMask (x a b c d : Rat) :
   a*x+b*(1-x)+c*(1-x)+d*x-(a+b+c+d)/2 =
     (a-b-c+d)*(x-1/2) := by grind

/-- First Borel--Cantelli exponent on N=41^n from p>=6, with denominator 2 cleared. -/
theorem towerTailSummableMargin (p : Nat) (hp : 6 ≤ p) : 2+2 ≤ p-2 := by omega

end Bgs.NativeShortClosedEchoPairFinite
#print axioms Bgs.NativeShortClosedEchoPairFinite.maskCovExpansion
#print axioms Bgs.NativeShortClosedEchoPairFinite.rowAndColumnCollision
#print axioms Bgs.NativeShortClosedEchoPairFinite.momentRootCap
#print axioms Bgs.NativeShortClosedEchoPairFinite.balancedRowShift
#print axioms Bgs.NativeShortClosedEchoPairFinite.twoStateMask
#print axioms Bgs.NativeShortClosedEchoPairFinite.towerTailSummableMargin
