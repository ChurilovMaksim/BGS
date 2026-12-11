import Std
namespace Bgs.NativeDressedComb
theorem fourier_slope (x y a b : Int) :
    2*x-2*y+6*a+8*b = 2*(x+3*a+4*b-y) := by omega
theorem midpoint_endpoint (x a b : Int) :
    let A := 3*a+4*b;
    let B := 2*a+3*b;
    -3*x*x+3*(x+A)*(x+A)-2*(x+A)*a+3*a*a+4*a*b =
      8*B*x+4*B*A := by
  dsimp
  grind
theorem raw_parity (a b : Int) :
    (3*a+4*b)*(2*a+3*b)-a*b = 2*(3*a*a+8*a*b+6*b*b) := by grind
#print axioms fourier_slope
#print axioms midpoint_endpoint
#print axioms raw_parity
end Bgs.NativeDressedComb
