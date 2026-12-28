import Std
namespace Bgs.MidpointHolonomyGuard

-- Exact integral T^t L=I cancellation in the inter-fibre Weyl phase.
theorem inter_fibre_phase (x y u v n m : Int) :
    (3*x-4*y+u)*(3*n+2*m)+(-2*x+3*y+v)*(4*n+3*m) - (x*n+y*m) =
       u*(3*n+2*m)+v*(4*n+3*m) := by grind

theorem normalized_hs_margins :
    (-2 : Rat)+(66/100)*(3*(1001/1000)-1) < -67/100 ∧
    (-1 : Rat)+(33/100)*((17/8)*(1001/1000)-1)+(66/100)*((1001/1000)-1)
        < -62/100 ∧
    (2:Rat)*(33/100)>3/5 := by decide +kernel

end Bgs.MidpointHolonomyGuard

#print axioms Bgs.MidpointHolonomyGuard.normalized_hs_margins
