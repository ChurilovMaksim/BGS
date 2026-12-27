import Std
/-! Narrow algebraic consequences of the finite Fourier triangle inequality. -/
namespace Bgs.NativeBroadDifferencePlateauWienerFinite

/-- Exact plateau phase-defect budget is zero if Fourier norm is one. -/
theorem exactPlateauBudget (A d : Nat) (h : d+2=2*A) (ha : A=1) :
    d=0 := by omega

/-- An approximate plateau may add a defect, but still requires it to
be paid if there is nonzero distant separation. -/
theorem approximatePlateau (A eps d : Nat) (h : d≤8*(A-1+eps))
    (ha : A=1) (he : eps=0) : d=0 := by omega

/-- Positive separation cannot coexist with an exact contractive budget. -/
theorem positiveSeparation (A K sep2 : Nat)
    (h : sep2≤8*K*K*A*(A-1)) (hsep : 0<sep2) :
    1<A := by
  by_cases hh : A≤1
  · have hz : A-1=0 := Nat.sub_eq_zero_of_le hh
    simp [hz] at h
    omega
  · omega

/-- Fourier plateau subtraction and a fixed positive support margin. -/
theorem marginBudget (A K δ target : Nat)
    (_hA : A=δ+1) (h : target≤8*K*K*A*δ) (ht : 0<target) :
    0<δ := by
  by_cases hd : δ=0
  · simp [hd] at h
    omega
  · omega

end Bgs.NativeBroadDifferencePlateauWienerFinite
#print axioms Bgs.NativeBroadDifferencePlateauWienerFinite.exactPlateauBudget
#print axioms Bgs.NativeBroadDifferencePlateauWienerFinite.approximatePlateau
#print axioms Bgs.NativeBroadDifferencePlateauWienerFinite.positiveSeparation
#print axioms Bgs.NativeBroadDifferencePlateauWienerFinite.marginBudget
