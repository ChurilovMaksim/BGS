import Bgs.PrimitiveEdgeFourierVariance

/-! Arithmetic of the classical smooth force (g_q-g_p)/2 at zero
coupling.  All π factors are stripped.  This file does not formalize
the pressure theorem or its complex perturbation disk. -/
set_option autoImplicit false
namespace Bgs.EdgeSineVariance
open PrimitiveEdgeFourierVariance

def weight (n : Mode) : Int := n.1 - n.2
def diagonal : Int :=
  (support.map fun n => (weight n)^2 * dot (coeff n) (coeff n)).sum
def lag1 : Int :=
  (intersections.map fun n => weight n * weight (T n) *
    dot (coeff n) (coeff (T n))).sum

set_option maxRecDepth 10000
set_option maxHeartbeats 8000000

theorem finite_force_variance :
    diagonal = 319658700 ∧ lag1 = 0 ∧
    160000 * diagonal = 3196587 * (4000:Int)^2 := by decide

theorem next_force_modes_vanish :
    (intersections.map fun n => weight (T n)) = [0,0] := by decide

theorem all_larger_lags (n : Mode) (hn : coeff n ≠ (0,0)) (r : Nat) :
    dot (coeff n) (coeff (iterate (r+2) n)) = 0 := by
  rw [no_further_overlap n hn r]
  simp [dot]

-- Exact last step of the stated one- and two-zero Cauchy remainders,
-- after denominators have been cleared. The scale ratio is 10^-61.
theorem rational_cauchy_margins :
    (12:Nat) * 10^27 * 10^34 < 13*(10^61-1) ∧
    (24:Nat) * 10^27 * 10^95 < 25*10^61*(10^61-1) := by decide

#print axioms finite_force_variance
#print axioms next_force_modes_vanish
#print axioms all_larger_lags
#print axioms rational_cauchy_margins
end Bgs.EdgeSineVariance
