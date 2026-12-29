import Lean

/-! Algebraic kernel for the finite-dimensional collision-tail proof.
The circular beta density, probability integrals, gap-sector argument, and
its operator interpretation are not formalized by the following kernels. -/
namespace Bgs.ReciprocalCollisionTailFinite

/-- Adjacent candidate exponents, expressed without division by a variable. -/
theorem adjacentIndexNumerator (s β : Rat) :
    (s * (1+β*(s+1)/2))*(2*s-3) -
      ((s-1)*(1+β*s/2))*(2*s-1) = β*s*(s-2)-1 := by grind

/-- In CUE the marked cluster gap away from exponent 8/3 factors exactly. -/
theorem cueExcessNumerator (s : Rat) :
    3*((s-1)*(1+s))-8*(2*s-3) = (s-3)*(3*s-7) := by grind

/-- The factor is positive for all integer sizes s>=4, without any upper
bound on the dimension. The cases 2 and 3 are covered separately. -/
theorem largeCueCluster (s : Int) (hs : 4 ≤ s) :
    0 < (s-3)*(3*s-7) := by
  exact Int.mul_pos (by omega) (by omega)

/-- Size two is subcritical for moments up to and including 8/3. -/
theorem cuePairNoncritical : (0:Int) < (2-3)*(3*2-7) := by decide

/-- The triple is exactly critical. -/
theorem cueTripleCritical : (3:Rat)*(3-1)*(1+3)=8*(2*3-3) := by grind

/-- Exact nested-box exponents at a tied pair of cluster sizes. -/
theorem tiedWeight (p h H i j D d : Rat) (h1 : D=p*h) (h2 : d=p*H) :
    D*i+d*j=p*(h*i+H*j) := by grind

end Bgs.ReciprocalCollisionTailFinite
