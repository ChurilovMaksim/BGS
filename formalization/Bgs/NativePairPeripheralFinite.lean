import Std

/-! Finite algebraic interface for native equal-offset pair peripheral
exclusion. The Floquet density, compact Lie algebra result, transcendence
and fixed-N spectral-radius proof remain mathematical, not formalized here. -/

namespace Bgs.NativePairPeripheralFinite

/-- Ratio of the two bare quadratic kernel numerators at x+a,x and x,x. -/
theorem bare_diagonal_ratio_numerator (x a : Int) :
    (3*(x+a)*(x+a)-2*(x+a)*x+3*x*x) -
      (3*x*x-2*x*x+3*x*x) = 4*x*a+3*a*a := by
  grind

/-- A reflection preserving bare diagonal phases at positions 0 and 1
has b² and b²−2b divisible by the odd modulus, hence b divisible by it.
This is the integer form of the native no-nonzero-center argument. -/
theorem reflection_center_zero
    (n b q0 q1 r : Int)
    (hn : n=2*r+1)
    (h0 : b*b=n*q0)
    (h1 : (b-1)*(b-1)-1=n*q1) :
    ∃ t : Int, b=n*t := by
  refine ⟨b-r*(q0-q1), ?_⟩
  grind

/-- In the unwrapped doubled frequency register, a vertical ±1 mode
cannot have an even doubled frequency; the finite absence of wrap is
checked separately in the exact proof. -/
theorem odd_vertical_frequency_not_even (a b k : Int)
    (ha : a=1 ∨ a= -1) (heq : 2*b-a=2*k) : False := by
  omega

/-- Fourier c_{2,0}=-i/400 and c_{-2,0}=+i/400 are distinct;
use the imaginary numerators in denominator 400. -/
theorem odd_physical_coefficient_witness : (-1:Int)≠1 := by decide

end Bgs.NativePairPeripheralFinite

#print axioms Bgs.NativePairPeripheralFinite.bare_diagonal_ratio_numerator
#print axioms Bgs.NativePairPeripheralFinite.reflection_center_zero
#print axioms Bgs.NativePairPeripheralFinite.odd_vertical_frequency_not_even
#print axioms Bgs.NativePairPeripheralFinite.odd_physical_coefficient_witness
