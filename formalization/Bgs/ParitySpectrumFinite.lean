import Lean

/-! Finite rational algebra for the odd parity harmonic and reciprocal-edge diagnostic.
Point process convergence, the Fredholm determinant, Fourier analysis and the
stationary limiting parity law are not formalized. -/
namespace Bgs.ParitySpectrumFinite

/-- The Bernoulli parity bound uses precisely its ordinary variance. -/
theorem bernoulliParitySquare (x : Rat) :
  (1-2*x)*(1-2*x)=1-4*x*(1-x) := by grind

/-- No independence or mark is needed for the empty-window lower bound. -/
theorem voidLower (core tail : Rat) (h : core+tail=1) (ht : tail≤1/4) :
  core-tail≥1/2 := by grind

/-- Squared mean defect, before division by the reciprocal-edge energy. -/
theorem weightedProjectionDefect (m e c : Rat) :
  e*(1-2*c*m+c*c*e)=e-m*m+(c*e-m)*(c*e-m) := by grind

/-- Exact optimum after the choice c*e=m; all quantities are finite rational. -/
theorem optimalProjectionDefect (m e c : Rat) (hc:c*e=m) :
  e*(1-2*c*m+c*c*e)=e-m*m := by
  have h := weightedProjectionDefect m e c
  rw [hc] at h
  grind

/-- The Fourier jump over a sign switch is twice the signed orientation. -/
theorem signJump (s : Rat) : s-(-s)=2*s := by grind

end Bgs.ParitySpectrumFinite
