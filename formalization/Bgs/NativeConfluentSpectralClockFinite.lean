import Lean
/-! Finite algebraic margins; not a formalization of transcendence, imaginary-time asymptotics, or all minors. -/
namespace Bgs.ConfluentSpectralClock

/-- Exchanging two misassigned distinct-clock exponents gains the scale gap times the clock gap. -/
theorem rearrangementSwap (a b k l : Int) : (a*k+b*l)-(a*l+b*k)=(a-b)*(k-l) := by grind

/-- The order-three within-block signed tie is the honest Vandermonde even for negative labels. -/
theorem signedBlockThree (a b c : Int) :
 (b*c^2-c*b^2)-(a*c^2-c*a^2)+(a*b^2-b*a^2)=(b-a)*(c-a)*(c-b) := by grind

/-- The second Euler jet contains the second derivative with a nonzero diagonal coefficient away from zero. -/
theorem secondEulerMonomial (m y v : Int) : m^2*y^2*v=(m*(m-1)+m)*y^2*v := by grind

/-- Sharp nonnative counterexample factor for clocks 0,1,2,5 and profile (2,2). -/
theorem ordinaryNotConfluent (z : Int) :
 3*z^7-8*z^6+5*z^5+5*z^3-8*z^2+3*z = z*(z-1)^4*(3*z^2+4*z+3) := by grind

/-- The union of two sparse profiles counts the larger allowable jet at every node. -/
theorem unionTwoProfiles (a b : Nat) : max a b + min a b = a+b := by omega
end Bgs.ConfluentSpectralClock
#print axioms Bgs.ConfluentSpectralClock.rearrangementSwap
#print axioms Bgs.ConfluentSpectralClock.signedBlockThree
#print axioms Bgs.ConfluentSpectralClock.secondEulerMonomial
#print axioms Bgs.ConfluentSpectralClock.ordinaryNotConfluent
#print axioms Bgs.ConfluentSpectralClock.unionTwoProfiles
