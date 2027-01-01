import Lean
/-! Finite rational/integer carry constituents only. No analytic Green bound or
physical operator fold formalized here. -/
namespace Bgs.OpenModularSwapStripeFinite

theorem windingCarry (a b x y c d f N k : Int)
    (h : a*x+b*y+f-y=N*k) :
  a*(x+N*c)+b*(y+N*d)+f-(y+N*d)=N*(k+a*c+b*d-d) := by grind

-- The exact anti-character phase difference is a lattice term, not cancellation
-- by opposite endpoint conjugation.
theorem sameSignCarry (q c0 ch k : Int) (raw : Int) (h : raw=k+q-c0-ch) :
  -raw-(c0+ch)= -k-q := by grind

theorem wrongConjugation (q c0 ch k : Int) (raw : Int) (h : raw=k+q-c0-ch) :
  -raw-(ch-c0)= -k-q+2*c0 := by grind

theorem affineEndpointSum (u v l N : Int) : (u-N*l)+(v+N*l)=u+v := by grind

theorem strictApertureMargin : (3400:Int)+600<4096 := by decide

#print axioms windingCarry
#print axioms sameSignCarry
#print axioms wrongConjugation
#print axioms affineEndpointSum
#print axioms strictApertureMargin
end Bgs.OpenModularSwapStripeFinite
