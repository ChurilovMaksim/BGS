import Std

/-! Exact finite arithmetic for forcing margins and a positive nonnormal
transfer. No analytic resolvent, contour, or asymptotic result is formalized. -/

set_option autoImplicit false
set_option maxHeartbeats 8000000
namespace Bgs.NativeFGRTwistedResolventGuard

theorem forcing_margin :
    (800000 : Nat)+3 < 801000 ∧ 801*10 < 12*100*7 ∧
    4*(40000*10^6+2*10^9+801^2) < 10^12 ∧ 2 < 4 := by decide

theorem connector_margin :
    (9999 : Nat)*21*22*10^6 >
      10000*20*22*(10^6+16)+10000*21*10^6 ∧
    22*16 < 10^6 ∧ 4*1000+22*16 < 300*16 := by decide

def idx : List Nat := [0,1,2,3]

def walsh1 (i : Nat) : Int := if i%2==0 then 1 else -1
def walsh2 (i : Nat) : Int := if i<2 then 1 else -1
def walsh3 (i : Nat) : Int := walsh1 i*walsh2 i

def A12 (i j : Nat) : Int :=
  walsh1 i*walsh2 j + walsh2 i*walsh3 j

def trWeighted (A : Nat → Nat → Int) : Int :=
  (idx.map (fun i => (3+walsh1 i+walsh2 i)*A i i)).sum

def mm (A B : Nat → Nat → Int) (i j : Nat) : Int :=
  (idx.map (fun k => A i k*B k j)).sum

theorem positive_nonnormal_toy :
    idx.all (fun i => idx.all (fun j => decide (3+A12 i j>0))) = true ∧
    idx.all (fun i => decide ((idx.map (fun j => 3+A12 i j)).sum = 12)) = true ∧
    (idx.map (fun i => A12 i i)).sum = 0 ∧
    (idx.map (fun i => mm A12 A12 i i)).sum = 0 ∧
    trWeighted A12 = 4 ∧ trWeighted (mm A12 A12) = 16 ∧
    idx.all (fun i => idx.all (fun j => decide (mm A12 (mm A12 A12) i j=0))) = true := by
  decide

#print axioms forcing_margin
#print axioms connector_margin
#print axioms positive_nonnormal_toy

end Bgs.NativeFGRTwistedResolventGuard
