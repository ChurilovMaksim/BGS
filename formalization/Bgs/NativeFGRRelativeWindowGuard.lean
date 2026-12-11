import Std

/-! Exact finite arithmetic of the relative FGR window. This does not
formalize routing, analytic resolvents, trace convergence, or spectral gaps. -/

set_option autoImplicit false
set_option maxHeartbeats 8000000
namespace Bgs.NativeFGRRelativeWindowGuard

def D : Nat := 2000000
def betaDen : Nat := 10^12

def rawRouting : Nat := 24 * max (7*4^2) (max (2*13^2) (3*11^2)) + 49*18*8^2

theorem routing_constant :
    rawRouting = 65160 ∧ 1+16*rawRouting < D := by
  unfold rawRouting D
  decide

theorem native_dual_weight_box :
    (10 : Nat)^2 > 2*7^2 ∧ 56*10 < 51*11 ∧ 5*22 < 8*2*7 := by decide

def decomposedScalar : Nat := 5 + 15*22*2 + (22^2*30)*2 + 22*15
def decomposedVector : Nat := 15 + 15*2^2*22

theorem relative_remainder_boxes :
    121*decomposedScalar < 100*37000 ∧ 11*decomposedVector < 10*1500 := by
  unfold decomposedScalar decomposedVector
  decide

theorem radial_resolvent_box :
    (10000-1 : Nat)*21*22*1000000 >
      10000*22*20*(1000000+30) + 10000*21*1000000 := by decide

theorem literal_window_margin :
    2*D < 4*D-1 ∧
    4*D*(2*37000*betaDen + 1500^2) < betaDen^2 ∧
    4*D < 160000*3^3*betaDen^2 ∧
    betaDen*10^68 = 10^80 := by
  unfold D betaDen
  decide

#print axioms routing_constant
#print axioms native_dual_weight_box
#print axioms relative_remainder_boxes
#print axioms radial_resolvent_box
#print axioms literal_window_margin

end Bgs.NativeFGRRelativeWindowGuard
