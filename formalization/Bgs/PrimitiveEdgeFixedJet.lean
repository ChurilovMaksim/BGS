import Bgs.PrimitiveEdgeFourierVariance

/-! Exact Fourier sums for the gradient and Hessian of the original midpoint
kick at (0,0) and (1/2,0). The underlying coefficient convention is fixed in
`Bgs.PrimitiveEdgeFourierVariance`. No unstable-manifold or Hölder argument
is formalized here. -/
set_option autoImplicit false
namespace Bgs.PrimitiveEdgeFixedJet
open Bgs.PrimitiveEdgeFourierVariance

/-- Character evaluated at (j/2,0): elsewhere the Hessian is not this sum. -/
def phase (j : Int) (n : Mode) : Int := if (j*n.1)%2 == 0 then 1 else -1

/-- First derivative sums use the imaginary coefficient; second derivatives
use its real part. The common factors are −2π/4000 and −4π²/4000,
respectively. -/
def rawJet (j : Int) : List Int :=
  let sf := fun (f : Mode → Int) => (support.map (fun n => phase j n * f n)).sum
  [sf (fun n => n.1*(coeff n).2), sf (fun n => n.2*(coeff n).2),
   sf (fun n => n.1*n.1*(coeff n).1), sf (fun n => n.1*n.2*(coeff n).1),
   sf (fun n => n.2*n.2*(coeff n).1)]

set_option maxRecDepth 10000
set_option maxHeartbeats 8000000

/-- In particular b/π² is −19606/125 at zero and 24306/125 at the
horizontal half-period. Both gradients and the other Hessian entries vanish. -/
theorem jets :
    rawJet 0 = [0,0,156848,0,0] ∧
    rawJet 1 = [0,0,-194448,0,0] ∧
    -(156848 : Int)*125 = -19606*1000 ∧
    -(-194448 : Int)*125 = 24306*1000 := by decide

#print axioms jets
end Bgs.PrimitiveEdgeFixedJet
