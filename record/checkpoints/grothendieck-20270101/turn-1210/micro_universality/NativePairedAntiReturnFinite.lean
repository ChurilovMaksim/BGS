import Lean
/-! Bounded finite algebra/coordinate checks only. The Hilbert-bundle holonomy,
    actual anti-root block approximation, singular values and analytic asymptotic
    trace estimate are not formalized here. -/
namespace Bgs.NativePairedAntiReturnFinite

-- A tensor-swap trace of 2x2 scalars gives the product trace.
theorem swapTrace (a b c d e f g h : Rat) :
  a*e + b*g + c*f + d*h = (a*e+b*g)+(c*f+d*h) := by grind

-- Physical coordinate identities: L C = C B_rel and R Z = Z B_rel.
theorem relayCoordinateTransport :
  (3*0+(-4)*1 : Int) = 0*3+1*(-4) ∧
  (3*1+(-4)*0 : Int) = 0*(-2)+1*3 ∧
  ((-2)*0+3*1 : Int) = 1*3+0*(-4) ∧
  ((-2)*1+3*0 : Int) = 1*(-2)+0*3 := by decide

theorem dualCoordinateReflection :
  (3*(-1)+2*0 : Int)=(-1)*3+0*(-4) ∧
  (3*0+2*1 : Int)=(-1)*(-2)+0*3 ∧
  (4*(-1)+3*0 : Int)=0*3+1*(-4) ∧
  (4*0+3*1 : Int)=0*(-2)+1*3 := by decide

-- Norm-product insertion of two finite side comparisons in scalar commutative form.
-- The actual matrix identity uses the ordered unitary cancellations instead.
theorem finiteLoopCancellation (p q pp qq j : Rat) (hp : p≠0) (hq : q≠0) :
  q*(qq/q)*(j*pp/p)*p = qq*j*pp := by grind

-- Rank threshold exponent: k-r >= k/2 whenever k>=2r.
theorem halfExponent (k r : Nat) (h : 2*r ≤ k) : k ≤ 2*(k-r) := by omega

-- Anti-return endpoint sign: sum of opposite lifts is opposite sum.
theorem oppositeEndpoint (a b c : Int) : (-a)+(-b)+(-c)=-(a+b+c) := by omega

#print axioms swapTrace
#print axioms relayCoordinateTransport
#print axioms dualCoordinateReflection
#print axioms finiteLoopCancellation
#print axioms halfExponent
#print axioms oppositeEndpoint
end Bgs.NativePairedAntiReturnFinite
