import Bgs.PrimitiveEdgeFourierVariance

/-!
Selected exact obligations for the phase-aligned native FGR estimate.
This finite module does not formalize the weighted-space Schur argument,
Haar comparison, or any of the analytic spectral conclusions.
-/

set_option autoImplicit false
set_option maxHeartbeats 8000000
namespace Bgs.NativeFGRPhaseAlignmentGuard

open Bgs.PrimitiveEdgeFourierVariance

def cat (n : Mode) : Mode := (3*n.1+2*n.2,4*n.1+3*n.2)

theorem signed_native_pairs :
    cat (1,-1) = (1,1) ∧ cat (-1,1) = (-1,-1) ∧
    coeff (1,-1) = (6,-8) ∧ coeff (1,1) = (6,8) ∧
    coeff (-1,1) = (6,8) ∧ coeff (-1,-1) = (6,-8) := by decide

theorem paired_directional_boxes :
    (6 : Nat)^2+8^2 = 100 ∧ 12*5 = 10*6 ∧
    21^2 < 18*25 ∧ 3*83^2 > 2*100^2 ∧ 12 < 2*(10000-1) := by decide

def middle : Nat := 8*22*2 + 2*(22^2*2*8) + 22*8

theorem relative_uniform_boxes :
    121*(3*middle+8) < 300*20000 ∧
    11*8*(1+4*22) < 10*800 ∧
    (9999 : Nat)*21*22*10^6 >
      10000*20*22*(10^6+16)+10000*21*10^6 ∧
    (4 : Nat)*(2*20000*10^6+800^2) < 10^12 := by
  unfold middle
  decide

theorem neighbor_frame_margin :
    (4 : Nat)*4 = 16 ∧ 3*4 = 4*3 ∧
    40*22 < 128*7 ∧ (200*128)^2 = 655360000 := by decide

#print axioms signed_native_pairs
#print axioms paired_directional_boxes
#print axioms relative_uniform_boxes
#print axioms neighbor_frame_margin

end Bgs.NativeFGRPhaseAlignmentGuard
