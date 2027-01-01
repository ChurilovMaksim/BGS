import Std
/-! Exact scalar arithmetic ingredients for the restart and multiscale prefix bounds. -/
namespace RestartedMultiscaleFinite
/-- The algebraic restart identity behind Ky Fan capture. -/
theorem restartGap (a x y z : Rat) (h : x=a*z+(1-a)*y) :
  a*(z-x)=(1-a)*(x-y) := by grind
/-- The prefix form of the same identity, in scalar weights. -/
theorem restartPrefixGap (w x p q : Rat) (h : x=p+w*q) :
  p-(1-w)*x=w*(x-q) := by grind
/-- Weighted branch errors can be read in either input order. -/
theorem symmetricBracketOrder (a b : Rat) : (a-b)*(a-b)=(b-a)*(b-a) := by grind
/-- High input vs low output square-root coordinate: exact difference identity. -/
theorem weightedSquareRootIdentity (x y : Rat) :
  4*(x-y)*(x-y)-x*x=(x-2*y)*(3*x-2*y) := by grind
/-- Coarea sum of four-threshold contributions on two coordinates. -/
theorem coareaFourThreshold (a b : Rat) : a/4+b/4=(a+b)/4 := by grind
/-- Two weighted independent inputs carry exactly unit product mass. -/
theorem bilinearCovarianceMass (a b c d : Rat) (h1 : a+b=1) (h2 : c+d=1) :
  a*c+a*d+b*c+b*d=1 := by grind
end RestartedMultiscaleFinite
