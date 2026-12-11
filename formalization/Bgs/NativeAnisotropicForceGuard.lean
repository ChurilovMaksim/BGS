import Bgs.PrimitiveEdgeFourierVariance

/-!
Selected integer and denominator-cleared bounds used in the balanced
anisotropic Fourier majorant. This is finite arithmetic, not a proof of
Koopman analytic Taylor convergence or of the fixed-map trace estimate.
-/

set_option autoImplicit false
set_option maxRecDepth 10000
set_option maxHeartbeats 8000000

namespace Bgs.NativeAnisotropicForceGuard

open Bgs.PrimitiveEdgeFourierVariance

/-- Upper bounds for 4000 times the native Fourier moduli. -/
def majorant (n : Mode) : Nat :=
  if n.2 == 0 then (coeff n).1.natAbs + (coeff n).2.natAbs
  else 5 * (r4 n.1).natAbs

def weightedNativeSum : Nat :=
  (support.map (fun n => majorant n * (n.1.natAbs + n.2.natAbs))).sum

theorem finite_native_sum : weightedNativeSum = 29660 := by decide

/-- After multiplying by the positive denominator of (44/7)/4000,
this is the strict W<50 comparison. The pi estimate is not asserted here. -/
theorem native_wiener_box : 44 * weightedNativeSum < 50 * 7 * 4000 := by decide

theorem native_support_radius :
    support.all (fun n => (n.1.natAbs ≤ 9) && (n.2.natAbs ≤ 1)) = true := by decide

/-- The rational square tests underlying 0<3-2√2<1/5. -/
theorem inverse_pell_ratio_boxes : (7 : Nat)^2 < 2*5^2 ∧ 2*2^2 < 3^2 := by decide

def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n

/-- The rational Taylor majorant at 9/8 has a common denominator
71·8^9·9!, including a geometric tail starting at term nine. -/
def expBoxDenominator : Nat := 71*8^9*fac 9
def expBoxNumerator : Nat :=
  ((List.range 9).map (fun j => 71*9^j*8^(9-j)*(fac 9 / fac j))).sum + 80*9^9

theorem rational_exp_box : 10*expBoxNumerator < 31*expBoxDenominator := by decide

/-- The rising-bound coefficient is smaller than 3/1000 at time 10^-6,
using both rational boxes and the exact native weighted score. -/
theorem rising_budget :
    1000*2*44*weightedNativeSum*31*7 < 3*7*4000*10*10^6 := by decide

theorem bare_minus_rise_remains_negative : (-50 : Int)+3 < -40 := by decide

#print axioms finite_native_sum
#print axioms native_wiener_box
#print axioms native_support_radius
#print axioms inverse_pell_ratio_boxes
#print axioms rational_exp_box
#print axioms rising_budget
#print axioms bare_minus_rise_remains_negative

end Bgs.NativeAnisotropicForceGuard
