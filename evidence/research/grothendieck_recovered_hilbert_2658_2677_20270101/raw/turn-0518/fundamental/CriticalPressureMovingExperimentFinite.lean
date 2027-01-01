import Lean

/-! Finite algebraic checks for the two-sided Bernstein strip contraction,
Casimir normalization, and determinant-preserving charge blocks. -/
namespace Bgs.CriticalPressureMovingExperimentFinite

theorem stripBookkeeping (D l u v : Int) :
    (D-l-u-v)+(l+u-v)=D-2*v := by grind

theorem transposedColumnIndex (l u v : Int) : (l+u-v)-u+v=l := by grind

theorem mixedFirstColumn (p q : Rat) : p*q-1=q*p-1 := by grind

theorem mixedSecondColumnWithDualSingle (p p₂ q : Rat) :
    (p^2-p₂)*q/2 - p = ((p^2-p₂)/2)*q - p*1 := by grind

theorem conjugatedRowColumnCorrection (p p₂ q q₂ : Rat) :
    ((p^2-p₂)/2)*((q^2+q₂)/2)-p*q+1 =
    (p^2-p₂)*(q^2+q₂)/4 - (p*q-1) := by grind

theorem shiftedCasimirSquare (m b V : Rat) :
    m^2+2*m*b+(V+b^2) = (m+b)^2+V := by grind

theorem linearHeightCost (j l N : Int) (hj : 0 ≤ j) (hl : j ≤ l) :
    j*(N-l) ≤ j*(N-j) := by
  exact Int.mul_le_mul_of_nonneg_left (by omega) hj

theorem rescaledCasimirMultiplier (t correction n : Rat) (h : n≠0) :
    t*(correction/n)/2 = t*correction/(2*n) := by grind

theorem zeroTotalChargeWithinBand (m h N : Int) (hN : 0 < N)
    (hs : -N<h) (hl : h<N) (hm : m*N+h=0) : m=0 ∧ h=0 := by
  by_cases a : m=0
  · grind
  · by_cases b : m>0
    · have hh : 1 ≤ m := by omega
      have h1 : N ≤ m*N := by simpa using Int.mul_le_mul_of_nonneg_right hh (Int.le_of_lt hN)
      grind
    · have hh : m ≤ -1 := by omega
      have h1 : m*N ≤ -N := by simpa using Int.mul_le_mul_of_nonneg_right hh (Int.le_of_lt hN)
      grind

theorem projectiveSourceTailExponent (u l a η : Rat) :
    -(a/2)*(l+u)+η*(l+u)=-(a/2-η)*l-(a/2-η)*u := by grind

#print axioms stripBookkeeping
#print axioms transposedColumnIndex
#print axioms mixedFirstColumn
#print axioms mixedSecondColumnWithDualSingle
#print axioms conjugatedRowColumnCorrection
#print axioms shiftedCasimirSquare
#print axioms linearHeightCost
#print axioms rescaledCasimirMultiplier
#print axioms zeroTotalChargeWithinBand
#print axioms projectiveSourceTailExponent
end Bgs.CriticalPressureMovingExperimentFinite
