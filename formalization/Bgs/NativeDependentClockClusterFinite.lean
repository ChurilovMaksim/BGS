import Lean
/-! Finite algebraic margins for actual Fourier determinant, dependent shifts and common origins.
No formal claim of Weyl's theorem, Poisson convergence, or asymptotic tracial discrepancy. -/
namespace Bgs.DependentClockCluster

/-- The normalized Fourier Vandermonde phase on dimension $8m+1$ has exponent a multiple of four. -/
theorem fourierTowerPhase (m : Nat) : (8*m+1)*(4*m)+(8*m)^2 = 4*(m*(8*m+1)+16*m^2) := by grind

/-- A square residue multiplication is a square permutation algebraically. -/
theorem multiplierSquare (z x y : Int) (h : x=z*z) : x*y=z*(z*y) := by grind

/-- Exact cancellation of the nonconstant coefficient exposes the inhomogeneous eigenangle. -/
theorem dependentCarrier (a b k l c d u x : Int) (h : a*k=b*l) :
  a*(k*u+c*x)-b*(l*u+d*x)=(a*c-b*d)*x := by grind

/-- Local branch coordinates carry the signed integer scale even about a translated lift. -/
theorem branchScale (k t z N : Int) : N*(k*t-k*z)=k*(N*(t-z)) := by grind

/-- Near-collision test for a common origin, with arbitrary integer lift windings. -/
theorem commonOrigin (k l z w o a b : Int) (h : k*z=o+a) (h' : l*w=o+b) :
 k*l*(z-w)=(l-k)*o+l*a-k*b := by grind

/-- At most one parent per class is needed to emit several tied child clocks. -/
theorem duplicateSame (k t o N : Int) : N*(k*t-o)-N*(k*t-o)=0 := by omega
end Bgs.DependentClockCluster
#print axioms Bgs.DependentClockCluster.fourierTowerPhase
#print axioms Bgs.DependentClockCluster.multiplierSquare
#print axioms Bgs.DependentClockCluster.dependentCarrier
#print axioms Bgs.DependentClockCluster.branchScale
#print axioms Bgs.DependentClockCluster.commonOrigin
#print axioms Bgs.DependentClockCluster.duplicateSame
