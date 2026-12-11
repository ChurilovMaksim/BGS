import Bgs.PrimitiveEdgeFourierVariance

/-!
Selected denominator-cleared and native-support checks for the strong
deck/Bloch cap constants. No logarithmic limit, operator estimate, or
Bloch analytic identity is asserted by this finite Lean module.
-/

set_option autoImplicit false
set_option maxRecDepth 10000
set_option maxHeartbeats 8000000

namespace Bgs.NativeStrongDeckBlochGuard
open Bgs.PrimitiveEdgeFourierVariance

def nativeModulusUpper (n : Mode) : Nat :=
  if n.2 == 0 then (coeff n).1.natAbs + (coeff n).2.natAbs
  else 5 * (r4 n.1).natAbs

def nativeSum : Nat := (support.map nativeModulusUpper).sum
def nativeWeightedSum : Nat :=
  (support.map (fun n => nativeModulusUpper n * (n.1.natAbs+n.2.natAbs))).sum

theorem finite_native_scores : nativeSum = 4680 ∧ nativeWeightedSum = 29660 := by decide

/-- For nonzero second harmonics, the first harmonic is at most eight. -/
theorem sharper_shift_support :
    support.all (fun n => if n.2 == 0 then (n.1.natAbs ≤ 9)
      else (n.1.natAbs ≤ 8) && (n.2.natAbs ≤ 1)) = true := by decide

def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n

/-- For x=a/b, the degree-d Taylor sum plus a geometric upper bound
for its tail has the following positive common denominator. -/
def expDen (a b d : Nat) : Nat :=
  b^(d+1)*fac (d+1)*((d+2)*b-a)

def expNum (a b d : Nat) : Nat :=
  ((List.range (d+1)).map (fun j =>
    a^j*b^(d+1-j)*(fac (d+1) / fac j)*((d+2)*b-a))).sum
      + a^(d+1)*(d+2)*b

theorem lambda_logarithm_box :
    100*expNum 160 91 22 < 581*expDen 160 91 22 ∧
    281^2 < 2*(200:Nat)^2 := by decide

theorem log10_box : expNum 23 10 24 < 10*expDen 23 10 24 := by decide

theorem damping_and_shift_boxes :
    2*(78:Nat)^2 > 110^2 ∧ 3^144 < 10^69 ∧
    700*3^144*100 < 6*10^80 := by decide

theorem cap_margin_boxes :
    (99:Nat)^2 > 2*70^2 ∧ 50*1591 < 91*875 ∧
    22*9-2*91 = 16 ∧ 3*23-(8*8:Nat) = 5 := by decide

theorem truncation_box : 3 * 104 * 100 < (10 : Nat)^5 := by decide

#print axioms finite_native_scores
#print axioms sharper_shift_support
#print axioms lambda_logarithm_box
#print axioms log10_box
#print axioms damping_and_shift_boxes
#print axioms cap_margin_boxes
#print axioms truncation_box

end Bgs.NativeStrongDeckBlochGuard
