import Lean
/-! Exact algebraic identities for the actual-basis resolvent comparison.
Matrix analytic inequalities and microscopic limits are not claimed as formalized. -/
namespace Bgs.UngaugedSubspacingResolventFinite
structure Pair where
  re:Int
  im:Int
deriving DecidableEq

def plus (x y:Pair):Pair := ⟨x.re+y.re,x.im+y.im⟩
def times (x y:Pair):Pair := ⟨x.re*y.re-x.im*y.im,x.im*y.re+x.re*y.im⟩
def cnj (x:Pair):Pair := ⟨x.re,-x.im⟩
def mag (x:Pair):Int := x.re^2+x.im^2
theorem gaussIntNorm (x y:Pair):mag (times x y)=mag x*mag y := by
  simp [mag,times]; grind
theorem normExpansion (x y:Pair):
    mag (plus x y)-mag x=2*(times (cnj x) y).re+mag y := by
  simp [mag,plus,times,cnj];grind

-- Cleared scalar resolvent identity for reciprocals of nonzero denominators,
-- no commutative surrogate is used for the analytic noncommutative proof.
theorem clearedSecondResolvent (a d : Rat) :
    a^2-a*(a-d)=d*(a-d)+d^2 := by grind
-- Finite Poisson identity on general complex character z*e^{it}=u+iv.
theorem clearedPoisson (u v : Rat) :
    2*(1-u)-((1-u)^2+v^2)=1-u^2-v^2 := by grind
-- For two real normals, every Wick pairing for the square of a quadratic
-- polynomial. Crossed and contraction terms are both needed.
theorem threeWickPairings (a b c d : Rat) :
   (a^2+b^2+c^2+d^2)+(a^2+2*b*c+d^2)+(a+d)^2
    =3*a^2+(b+c)^2+2*a*d+3*d^2 := by grind
theorem fourthMomentSameNoise (p q : Rat) :
   3*p^4+6*p^2*q^2+3*q^4=3*(p^2+q^2)^2 := by grind
theorem crossCauchyRemainder (b c : Int) :
   b^2+c^2-2*b*c=(b-c)^2 := by grind
-- Scale identities after kappa=k² lambda/(a²L), then 3rd-order RMS
-- remainders can be compared uniformly with kappa for moving a and k.
theorem fourthGaugeRatio (k lam a L N : Rat) (ha:a≠0) (hL:L≠0) (hN:N≠0) :
 (k^2*lam/(a^2*L))^2*a^2*L^6/N=k^4*lam^2*L^4/(N*a^2) := by grind
theorem sixthGaugeRatio (k lam a L N : Rat) (ha:a≠0) (hL:L≠0) (hN:N≠0) :
 (k^2*lam/(a^2*L))^3*a^2*L^9/N=k^6*lam^3*L^6/(N*a^4) := by grind
#print axioms gaussIntNorm
#print axioms normExpansion
#print axioms clearedSecondResolvent
#print axioms clearedPoisson
#print axioms threeWickPairings
#print axioms fourthMomentSameNoise
#print axioms crossCauchyRemainder
#print axioms fourthGaugeRatio
#print axioms sixthGaugeRatio
end Bgs.UngaugedSubspacingResolventFinite
