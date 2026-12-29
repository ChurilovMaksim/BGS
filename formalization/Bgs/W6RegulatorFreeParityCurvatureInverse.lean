import Lean

/-! Exact finite ingredients in regulator-free parity curvature and its inverse.
The infinite-dimensional asymptotic and analytic comparison are not formalized. -/
namespace Bgs.W6RegulatorFreeParityCurvatureInverse

/-- With distinct directed distances no two opposite parity jumps cancel. -/
theorem signedJumpSquare (s : Int) (h : s=1 ∨ s= -1) :
    (4*s)^2=16 := by rcases h with h | h <;> subst s <;> decide

/-- Repeated directed distances can erase positive atoms: this is why the
arbitrary competing array cannot be assumed collision-free in advance. -/
theorem collisionMayErase (a b : Int) (h : a=b) :
    4*a+(-4)*b=0 := by grind

/-- The measured initial slope recovers the number of odd-multiplicity sites. -/
theorem initialSlopeRequiresAll (M N : Int) (h : -2*M= -2*N) : M=N := by omega

/-- Constant cyclic differences summing to zero vanish, here on a genuine
odd cycle of length five. -/
theorem balancedCyclicCharge (a b c d e k : Int)
    (h1 : e-a=k) (h2 : a-b=k) (h3 : b-c=k) (h4 : c-d=k) (h5 : d-e=k) :
    k=0 ∧ a=b ∧ b=c ∧ c=d ∧ d=e := by omega

/-- In a free additive positive monoid, at the distinguished coordinate
a singleton has exactly one contributor. -/
theorem singletonPositiveCoordinate (a b : Nat) (h : a+b=1) :
    (a=1 ∧ b=0) ∨ (a=0 ∧ b=1) := by omega

/-- No positive token can appear outside a specified singleton support. -/
theorem singletonOutsideCoordinate (a b : Nat) (h : a+b=0) :
    a=0 ∧ b=0 := by omega

/-- Recovering N distinct true gap labels leaves no room for any additional label. -/
theorem fullGapExhaustion (N seen additional : Nat) (ht : seen=N)
    (hc : seen+additional≤N) : additional=0 := by omega

/-- Native off-diagonal curvature mass plus diagonal is the ordered-pair energy. -/
theorem traceCurvatureNormalization (N x sum : Rat) (h : N*sum=4*x) :
    N+(N*sum)/4=N+x := by grind

/-- The equal-mass two clusters carry the Cartesian-product number of cross pairs. -/
theorem crossPairBudget (k d errors : Nat) (h : d=k*k+errors) : k*k≤d := by omega

/-- A strictly smaller second packet amplitude cannot annull the first. -/
theorem secondPacketCannotCancel (a b erosion bound : Rat) (h1 : b≤a-bound)
    (h2 : erosion≤bound/2) : bound/2≤a-b-erosion := by grind

/-- Exact two-clock Lagrange identity underlying weighted packet Cauchy-Schwarz. -/
theorem packetCauchyDifference (a b u v : Rat) :
    (a^2+b^2)*(u^2+v^2)-(a*u+b*v)^2=(a*v-b*u)^2 := by grind

/-- Radial variation and signed convergence are different even when each
individual contribution is a normalized jump. -/
theorem pairedSignsWithNonzeroVariation (n : Int) :
    4*n+(-4)*n=0 ∧ 4*n+4*n=8*n := by grind

end Bgs.W6RegulatorFreeParityCurvatureInverse
