import Std
namespace Bgs.PulseMeshGuard

theorem mixed_quadratic (a b g0 gh : Rat) :
    -(1/2)*(a*a*g0+2*a*b*gh+b*b*g0)
      - (-(1/2)*(a*a*g0)) - (-(1/2)*(b*b*g0)) = -a*b*gh := by grind

theorem inverse_mesh_first (a b c d x y : Int) :
    d*(a*x+b*y)-b*(c*x+d*y) = (a*d-b*c)*x := by grind

theorem inverse_mesh_second (a b c d x y : Int) :
    -c*(a*x+b*y)+a*(c*x+d*y) = (a*d-b*c)*y := by grind

end Bgs.PulseMeshGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.PulseMeshGuard.mixed_quadratic
#print axioms Bgs.PulseMeshGuard.inverse_mesh_first
#print axioms Bgs.PulseMeshGuard.inverse_mesh_second
