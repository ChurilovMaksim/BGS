import Lean

/-! Exact finite rational scalar budgets. The cyclic grid, W6 local factorization,
    periodic block estimates, and asymptotic result are proved analytically. -/
namespace Bgs.NativeProtectedMixedInternalCancellationFinite

theorem combinedSourceSquare (a b da db : Rat) :
    (a^2-da)+(b^2-db)+2*a*b=(a+b)^2-da-db := by grind

theorem pairedCrossBudget (a b : Rat) (h : 0 ≤ (a-b)^2) :
    2*a*b ≤ a^2+b^2 := by grind

theorem cellProductBudget (J B R E : Rat)
    (hR : R=B*E) (hJ : J*B=1) :
    J*R=E := by grind

theorem sourceErrorSquare (a b : Rat) (h : 0 ≤ (a-b)^2) :
    (a+b)^2 ≤ 2*(a^2+b^2) := by grind

theorem crossBinResidual (whole same cross : Rat) (h : whole=same+cross) :
    cross= -same+whole := by grind

end Bgs.NativeProtectedMixedInternalCancellationFinite
