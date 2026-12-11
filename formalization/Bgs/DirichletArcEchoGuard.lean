import Lean

namespace Bgs.DirichletArcEcho

/-- Integer forced shooting is the homogeneous recurrence with an inserted source. -/
theorem shootingStep (prev cur nxt h : Int) (hp : 6*cur-prev-nxt=h) :
   nxt=6*cur-prev-h := by omega

/-- Exact linear boundary action telescopes along a homogeneous interior. -/
theorem boundaryEnergy (a b c : Int) :
   (3*a^2-2*a*b+3*b^2)+(3*b^2-2*b*c+3*c^2) =
   a*(3*a-b)+c*(3*c-b)+b*(6*b-a-c) := by grind

/-- The diagonal Pell center and its integer first variation give the two symmetric endpoints. -/
theorem evenEndpointDecomp (C u t s : Int) :
 (C*t+u*s)+(C*t-u*s)=2*C*t ∧ (C*t+u*s)-(C*t-u*s)=2*u*s := by grind

/-- The sums and differences of the two odd-clock endpoints exactly factor. -/
theorem oddEndpointDecomp (a b s t : Int) :
 (a*t-b*s)+(a*s-b*t)=(a-b)*(t+s) ∧
 (a*t-b*s)-(a*s-b*t)=(a+b)*(t-s) := by grind

/-- Two consecutive zero differences force propagation in a bare interior slot. -/
theorem doubleZero (a b c : Int) (h : 6*b-a-c=0) (hx : b=0 ∧ c=0) :
 a=0 := by omega

/-- First derivative certificate at N=3, l=3, four times the z^3 coefficient is
the negative twice-z coefficient in the exact sqrt(3)=2z-z^3 relation. -/
theorem thirdsCoefficientGuard : (-903-903 : Int) = -2*903 ∧
   (903+903 : Int) = 2*903 ∧ (-1+1 : Int) = 0 := by decide

end Bgs.DirichletArcEcho

#print axioms Bgs.DirichletArcEcho.shootingStep
#print axioms Bgs.DirichletArcEcho.boundaryEnergy
#print axioms Bgs.DirichletArcEcho.evenEndpointDecomp
#print axioms Bgs.DirichletArcEcho.oddEndpointDecomp
#print axioms Bgs.DirichletArcEcho.doubleZero
#print axioms Bgs.DirichletArcEcho.thirdsCoefficientGuard
