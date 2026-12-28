import Lean

/-! Scoped finite algebra for the multiparameter gauge metric. The Egorov,
operator-gap, quotient-space and Gaussian analytic probability limit are not asserted here. -/
namespace Bgs.NativeClassicalGaugeMetricFinite

/-- Polarization of a finite quadratic residual. -/
theorem polarization (a b : Rat) : (a+b)*(a+b)-(a-b)*(a-b)=4*a*b := by grind

/-- The diagonal pairing coefficient depends on the difference of perturbation directions. -/
theorem mixedDirection (x y dx dy : Rat) :
  ((x-y)+(dx-dy))*((x-y)+(dx-dy))=
  (x-y)*(x-y)+2*(x-y)*(dx-dy)+(dx-dy)*(dx-dy) := by grind

/-- Bare ordinary-position Fourier label followed by its inverse. -/
theorem bareLoop (x y : Int) :
  3*(3*x-2*y)+2*(-4*x+3*y)=x ∧ 4*(3*x-2*y)+3*(-4*x+3*y)=y := by omega

/-- Nonzero position label is transverse after one bare step. -/
theorem nonzeroTransverse (x : Int) (h : x≠0) : -4*x≠0 := by omega

/-- The classical norm-squared gauge identity before taking the quotient. -/
theorem gaugeZero (d x : Rat) (h : d+x=0) : (d+x)*(d+x)=0 := by rw [h]; grind

end Bgs.NativeClassicalGaugeMetricFinite
