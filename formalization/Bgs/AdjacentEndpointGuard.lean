import Std
namespace Bgs.AdjacentEndpointGuard
def twist (v : Int × Int) : Int × Int := (v.2, -v.1)
def classical (v : Int × Int) : Int × Int := (3*v.1-4*v.2, -2*v.1+3*v.2)
def dual (v : Int × Int) : Int × Int := (3*v.1+2*v.2,4*v.1+3*v.2)
theorem exact_endpoint_transport (a b : Int) :
    twist (dual (a,b)) = classical (twist (a,b)) := by
  simp [twist,dual,classical,Prod.mk.injEq]
  omega
theorem inverse_chord_determinant : ((3:Int)-1)*(3-1)-(-4)*(-2) = -4 := by decide
-- These are integer margins, not the analytic double-endpoint Egorov proof.
end Bgs.AdjacentEndpointGuard

-- Named axiom disclosures for the existing finite proofs; no proposition changes.
set_option pp.fullNames true
#print axioms Bgs.AdjacentEndpointGuard.exact_endpoint_transport
#print axioms Bgs.AdjacentEndpointGuard.inverse_chord_determinant
