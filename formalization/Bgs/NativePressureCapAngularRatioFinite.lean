import Lean

/-! Exact rational scalar algebra. The circle cap, trigonometric estimates,
    analytic averaging, and asymptotic statements are proved in the companion. -/
namespace Bgs.NativePressureCapAngularRatioFinite

theorem factorNumerator (Qr gamma delta c : Rat)
    (h : Qr-gamma+delta=c) :
    Qr+(delta-gamma)=c := by grind

theorem positiveThreshold (delta y G : Rat)
    (h : G<2*delta*y+delta^2)
    (hs : delta^2≤G/2) :
    G<4*delta*y := by grind

theorem quadraticBudget (delta y : Rat)
    (h : delta^2≤2*delta*y) :
    2*delta*y+delta^2≤4*delta*y := by grind

theorem averagedExponentBudget (D E U : Rat)
    (h : D≤E*U) :
    1+D≤1+E*U := by grind

theorem reflectedRadialFactor (c r : Rat) (hc : c≠0) (hr : r≠0) :
    c^2*(1/(c*r))=c/r := by grind

end Bgs.NativePressureCapAngularRatioFinite
